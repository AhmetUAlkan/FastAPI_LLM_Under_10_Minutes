# FastAPI + OpenAI Example 🚀

This repository contains a simple FastAPI application that connects to OpenAI’s API.  
It exposes a single endpoint (`/ask`) where you can send a prompt and get back an AI-generated response.  

This project is built for demonstration purposes (YouTube video) and can be used as a starting point for your own AI-powered apps.  

---

## 📦 Features
- FastAPI backend with a single `/ask` POST endpoint
- Integration with OpenAI’s API
- Easy-to-understand code structure
- Demonstrates best practices for API key management with environment variables

---

## ⚙️ Installation & Setup

### 1. Clone the repository
```bash
git clone https://github.com/your-username/fastapi-openai-example.git
cd fastapi-openai-example
````

### 2. Create a virtual environment (optional but recommended)

```bash
python -m venv venv
source venv/bin/activate   # On macOS/Linux
venv\Scripts\activate      # On Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set your OpenAI API key

You **must** set your OpenAI API key as an environment variable before running the app:

**Linux / macOS**

```bash
export OPENAI_API_KEY="your_api_key_here"
```

**Windows (PowerShell)**

```bash
setx OPENAI_API_KEY "your_api_key_here"
```

---

## ▶️ Running the App

Start the FastAPI server with:

```bash
uvicorn main:app --reload
```

Now open your browser at:
👉 [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

You can test the `/ask` endpoint directly from the interactive Swagger UI.

---

## 📬 Example Request

**POST** `http://127.0.0.1:8000/ask`

**Body:**

```json
{
  "prompt": "Write me a fun fact about space."
}
```

**Response:**

```json
{
  "answer": "Did you know that Venus rotates backwards compared to most planets?"
}
```

---

## 📺 YouTube

This project is explained in detail in my YouTube video. (https://youtu.be/dUCHfeUBC7A)

---

## 📄 License

This project is licensed under the MIT License.
