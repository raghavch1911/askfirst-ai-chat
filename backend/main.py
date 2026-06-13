from fastapi import FastAPI
from fastapi import HTTPException

from backend.database import engine
from backend.database import SessionLocal

from backend.models import Base
from backend.models import Thread
from backend.models import Message
from backend.models import Memory

from backend.llm import get_ai_response

Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.get("/")
def home():
    return {"message": "AI Chat Backend Running"}


@app.post("/thread")
def create_thread():

    db = SessionLocal()

    thread = Thread(
        title="New Chat"
    )

    db.add(thread)
    db.commit()
    db.refresh(thread)

    db.close()

    return {
        "id": thread.id,
        "title": thread.title
    }


@app.get("/threads")
def get_threads():

    db = SessionLocal()

    threads = db.query(Thread).all()

    result = []

    for t in threads:
        result.append({
            "id": t.id,
            "title": t.title
        })

    db.close()

    return result


@app.get("/thread/{thread_id}")
def get_messages(thread_id: int):

    db = SessionLocal()

    messages = (
        db.query(Message)
        .filter(Message.thread_id == thread_id)
        .all()
    )

    result = []

    for msg in messages:
        result.append({
            "role": msg.role,
            "content": msg.content
        })

    db.close()

    return result


@app.post("/chat")
def chat(data: dict):

    db = SessionLocal()

    thread_id = data.get("thread_id")
    user_message = data.get("message")

    if not thread_id:
        raise HTTPException(
            status_code=400,
            detail="Thread ID required"
        )

    if not user_message:
        raise HTTPException(
            status_code=400,
            detail="Message required"
        )

    # Validate thread exists
    thread = (
        db.query(Thread)
        .filter(Thread.id == thread_id)
        .first()
    )

    if not thread:
        raise HTTPException(
            status_code=404,
            detail="Thread not found"
        )

    # Auto title from first message
    if thread.title == "New Chat":

        title = user_message.strip()

        if len(title) > 40:
            title = title[:40] + "..."

        thread.title = title

    # Load universal memory
    memory_items = db.query(Memory).all()

    memory_text = "\n".join(
        [m.content for m in memory_items]
    )

    # Load thread history
    thread_messages = (
        db.query(Message)
        .filter(Message.thread_id == thread_id)
        .all()
    )

    messages_for_llm = []

    if memory_text:
        messages_for_llm.append(
            {
                "role": "system",
                "content": f"""
You are a helpful AI assistant.

Use the following user memory when relevant.

USER MEMORY:
{memory_text}
"""
            }
        )

    for msg in thread_messages:

        messages_for_llm.append(
            {
                "role": msg.role,
                "content": msg.content
            }
        )

    messages_for_llm.append(
        {
            "role": "user",
            "content": user_message
        }
    )

    # Generate response
    ai_response = get_ai_response(
        messages_for_llm
    )

    # Save user message
    db.add(
        Message(
            thread_id=thread_id,
            role="user",
            content=user_message
        )
    )

    # Save assistant response
    db.add(
        Message(
            thread_id=thread_id,
            role="assistant",
            content=ai_response
        )
    )

    # Store useful memory
    memory_keywords = [
        "my name is",
        "i am",
        "i study",
        "i work",
        "i live",
        "i like",
        "my favorite",
        "my hobby"
    ]

    lower_message = user_message.lower()

    for keyword in memory_keywords:

        if keyword in lower_message:

            exists = (
                db.query(Memory)
                .filter(Memory.content == user_message)
                .first()
            )

            if not exists:

                db.add(
                    Memory(
                        content=user_message
                    )
                )

            break

    db.commit()

    db.close()

    return {
        "response": ai_response
    }