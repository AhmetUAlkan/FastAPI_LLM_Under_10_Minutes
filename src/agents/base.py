from openai import OpenAI
import json
import inspect

class BaseAgent:
    def __init__(self, name: str, instructions: str, tools: list = None):
        self.name = name
        self.instructions = instructions
        self.tools = tools if tools else []
        self.client = OpenAI()
        self.messages = [{"role": "system", "content": instructions}]

    def run(self, user_message: str):
        """
        Runs the agent with the user message, handling tool calls automatically.
        Yields status updates as dictionaries.
        """
        self.messages.append({"role": "user", "content": user_message})
        
        # We need to format python functions into OpenAI tool definitions
        tool_definitions = [self._get_tool_definition(tool) for tool in self.tools] if self.tools else None
        
        while True:
            completion = self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=self.messages,
                tools=tool_definitions
            )
            
            message = completion.choices[0].message
            self.messages.append(message)
            
            if message.tool_calls:
                for tool_call in message.tool_calls:
                    function_name = tool_call.function.name
                    arguments = json.loads(tool_call.function.arguments)
                    
                    # Log the tool call
                    yield {"type": "log", "content": f"🤖 {self.name} is calling tool: `{function_name}`..."}
                    
                    # Find and execute the actual function
                    tool_function = next((t for t in self.tools if t.__name__ == function_name), None)
                    
                    if tool_function:
                        try:
                            # If the tool function itself returns a generator (for recursive agents),
                            # we need to yield from it
                            result = tool_function(**arguments)
                            
                            # Check if the result is a generator (streaming logs from sub-agent)
                            if inspect.isgenerator(result):
                                final_result = None
                                for item in result:
                                    if isinstance(item, dict) and item.get("type") == "log":
                                        yield item
                                    else:
                                        final_result = item
                                result = final_result
                            
                        except Exception as e:
                            result = f"Error executing tool: {str(e)}"
                            yield {"type": "log", "content": f"❌ Error executing {function_name}: {str(e)}"}
                            
                        self.messages.append({
                            "role": "tool",
                            "tool_call_id": tool_call.id,
                            "content": str(result)
                        })
                    else:
                        self.messages.append({
                            "role": "tool",
                            "tool_call_id": tool_call.id,
                            "content": f"Error: Tool {function_name} not found."
                        })
            else:
                yield {"type": "final", "content": message.content}
                return

    def _get_tool_definition(self, func):
        """
        Helper to convert a Python function into an OpenAI tool definition.
        Very basic implementation - ideally use Pydantic or docstring parsing.
        """
        sig = inspect.signature(func)
        parameters = {
            "type": "object",
            "properties": {},
            "required": []
        }
        
        for name, param in sig.parameters.items():
            param_type = "string" # Default to string for simplicity in this demo
            if param.annotation == int:
                param_type = "integer"
            
            parameters["properties"][name] = {
                "type": param_type,
                "description": f"Parameter {name}" 
            }
            if param.default == inspect.Parameter.empty:
                parameters["required"].append(name)
                
        return {
            "type": "function",
            "function": {
                "name": func.__name__,
                "description": func.__doc__ or "No description",
                "parameters": parameters
            }
        }