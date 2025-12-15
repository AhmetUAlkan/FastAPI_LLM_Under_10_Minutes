import streamlit as st
import requests
import json

# Constants
API_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="Colleague Agent", page_icon="🤖", layout="wide")

st.title("🤖 AI Colleague Agent")
st.markdown("Your multi-agent software development team.")

# Session State Initialization
if "messages" not in st.session_state:
    st.session_state.messages = []
if "repo_set" not in st.session_state:
    st.session_state.repo_set = False

# Sidebar: Repository Configuration
with st.sidebar:
    st.header("📁 Project Configuration")
    repo_url = st.text_input("GitHub Repository URL", placeholder="https://github.com/fastapi/fastapi")
    
    if st.button("Set Repository"):
        if repo_url:
            with st.spinner("Initializing Agents..."):
                try:
                    response = requests.post(f"{API_URL}/repo/set", json={"repo_url": repo_url})
                    if response.status_code == 200:
                        st.success("Repository loaded successfully!")
                        st.session_state.repo_set = True
                    else:
                        st.error(f"Error: {response.text}")
                except Exception as e:
                    st.error(f"Connection Error: {str(e)}")
        else:
            st.warning("Please enter a valid URL.")

# Main Chat Interface
if not st.session_state.repo_set:
    st.info("👈 Please set a GitHub Repository in the sidebar to start.")
else:
    # Display chat history
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Chat Input
    if prompt := st.chat_input("Ask your colleague agents..."):
        # Add user message to state
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # Get Agent Response
        with st.chat_message("assistant"):
            response_placeholder = st.empty()
            status_placeholder = st.status("Thinking...", expanded=True)
            full_response = ""
            
            try:
                response = requests.post(f"{API_URL}/agent/chat", json={"message": prompt}, stream=True)
                
                if response.status_code == 200:
                    for line in response.iter_lines():
                        if line:
                            data = json.loads(line)
                            if data["type"] == "log":
                                status_placeholder.write(data["content"])
                            elif data["type"] == "final":
                                full_response = data["content"]
                                response_placeholder.markdown(full_response)
                                status_placeholder.update(label="Finished!", state="complete", expanded=False)
                    
                    st.session_state.messages.append({"role": "assistant", "content": full_response})
                else:
                    st.error(f"Error: {response.text}")
            except Exception as e:
                st.error(f"Connection Error: {str(e)}")