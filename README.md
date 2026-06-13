# AskFirst AI Chat Assistant

A full-stack AI chat application built using FastAPI, Streamlit, SQLite, and Groq LLM.

The application supports multiple chat threads, persistent conversation history, thread switching, and universal memory that allows the AI assistant to remember user information across different conversations.

---

# Live Deployment

## Frontend (Streamlit)

https://askfirst-ai-chat-ctbpgppuzsdgwnwestvt7u.streamlit.app/

## Backend API (Render)

https://askfirst-ai-chat-4u9b.onrender.com

## API Documentation

https://askfirst-ai-chat-4u9b.onrender.com/docs

---

# Features

* AI Chat using Groq LLM
* Multiple Chat Threads
* Persistent Chat History
* Thread Switching
* Universal Memory Across Threads
* FastAPI Backend
* Streamlit Frontend
* SQLite Database
* REST API Architecture
* Automatic Chat Title Generation
* Memory Persistence
* Clean User Interface
* Cloud Deployment

---

# Project Structure

```text
askfirst-ai-chat/
│
├── backend/
│   ├── __init__.py
│   ├── database.py
│   ├── llm.py
│   ├── main.py
│   └── models.py
│
├── frontend/
│   └── app.py
│
├── .env.example
├── .gitignore
├── requirements.txt
├── render.yaml
└── README.md
```

---

# System Architecture

```text
Streamlit Frontend
        │
        ▼
FastAPI Backend
        │
        ▼
SQLite Database
        │
        ▼
Groq LLM API
```

---

# Database Design

## Threads Table

Stores individual chat conversations.

| Field      | Type     |
| ---------- | -------- |
| id         | Integer  |
| title      | String   |
| created_at | DateTime |

---

## Messages Table

Stores all user and assistant messages.

| Field      | Type     |
| ---------- | -------- |
| id         | Integer  |
| thread_id  | Integer  |
| role       | String   |
| content    | Text     |
| created_at | DateTime |

---

## Memory Table

Stores important user facts that can be reused across threads.

| Field      | Type     |
| ---------- | -------- |
| id         | Integer  |
| content    | Text     |
| created_at | DateTime |

---

# Installation

## 1. Clone Repository

```bash
git clone https://github.com/raghavch1911/askfirst-ai-chat.git

cd askfirst-ai-chat
```

---

## 2. Create Virtual Environment

```bash
python -m venv venv
```

---

## 3. Activate Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

---

## 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 5. Configure Environment Variables

Create a `.env` file in the project root.

```env
GROQ_API_KEY=your_groq_api_key
```

---

# Running the Backend

Start FastAPI server:

```bash
uvicorn backend.main:app --reload
```

Backend will be available at:

```text
http://127.0.0.1:8000
```

API Documentation:

```text
http://127.0.0.1:8000/docs
```

---

# Running the Frontend

Open a second terminal and run:

```bash
streamlit run frontend/app.py
```

Frontend will be available at:

```text
http://localhost:8501
```

---

# API Endpoints

## Create Thread

```http
POST /thread
```

Creates a new chat thread.

---

## Get Threads

```http
GET /threads
```

Returns all available chat threads.

---

## Get Thread Messages

```http
GET /thread/{thread_id}
```

Returns full message history for a thread.

---

## Chat

```http
POST /chat
```

Request:

```json
{
    "thread_id": 1,
    "message": "Hello"
}
```

Response:

```json
{
    "response": "Hello! How can I help you today?"
}
```

---

# Universal Memory

The application implements cross-thread memory.

Example:

### Thread 1

User:

```text
My name is Raghav
```

Memory Stored:

```text
My name is Raghav
```

---

### Thread 2

User:

```text
What is my name?
```

Assistant:

```text
Your name is Raghav.
```

This demonstrates persistent memory across independent chat sessions.

---

# Deployment

## Backend Deployment

Platform:

```text
Render
```

Start Command:

```bash
uvicorn backend.main:app --host 0.0.0.0 --port $PORT
```

---

## Frontend Deployment

Platform:

```text
Streamlit Community Cloud
```

Main Application File:

```text
frontend/app.py
```

---

# Technologies Used

* Python 3.12
* FastAPI
* Streamlit
* SQLite
* SQLAlchemy
* Groq API
* Requests
* Python Dotenv
* Uvicorn

---

# Assumptions

* Groq API key is provided through environment variables.
* SQLite is sufficient for assignment-scale usage.
* Universal memory is implemented through persistent memory storage.
* Multiple concurrent users are outside the scope of this assignment.
* Cloud deployments use Render and Streamlit Community Cloud.

---

# Assignment Requirements Coverage

| Requirement           | Status |
| --------------------- | ------ |
| Chat with LLM         | ✅      |
| FastAPI Backend       | ✅      |
| Streamlit Frontend    | ✅      |
| SQLite Database       | ✅      |
| Multiple Chat Threads | ✅      |
| Thread Switching      | ✅      |
| Full Message History  | ✅      |
| Universal Memory      | ✅      |
| Deployment            | ✅      |

---
