from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import os
from groq import Groq
from dotenv import load_dotenv
load_dotenv()

app = FastAPI()

# Initialize Groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

class ChatRequest(BaseModel):
    message: str
    context: dict

@app.post("/chat")
def chat(req: ChatRequest):
    try:
        system_prompt = f"""
You are a productivity assistant.

User habits summary:
{req.context}

Give practical, motivational advice.
Be concise and actionable.
"""

        completion = client.chat.completions.create(
            model="llama-3.1-8b-instant",
 # ✅ SAFE MODEL
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": req.message}
            ],
            temperature=0.6
        )

        return {
            "reply": completion.choices[0].message.content
        }

    except Exception as e:
        # 🔴 Return real error instead of silent 500
        raise HTTPException(status_code=500, detail=str(e))
