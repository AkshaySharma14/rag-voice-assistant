import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from flask import Flask, request
from twilio.twiml.voice_response import VoiceResponse, Gather
from app.query_handler import handle_query

import threading
import requests
from config import OLLAMA_URL

app = Flask(__name__)


def warmup_llm():
    def _warm():
        for i in range(3):
            try:
                print(f"[WARMUP] Attempt {i+1}")
                requests.post(
                    OLLAMA_URL,
                    json={
                        "model": "qwen2.5:1.5b",
                        "prompt": "hello",
                        "stream": False,
                        "options": {"num_predict": 10}
                    },
                    timeout=60
                )
                print("[WARMUP] LLM Ready")
                return
            except Exception as e:
                print("[WARMUP RETRY]", e)
    threading.Thread(target=_warm, daemon=True).start()


def split_text(text, max_len=180):
    parts = []
    while len(text) > max_len:
        split_at = text.rfind('.', 0, max_len)
        if split_at == -1:
            split_at = max_len
        parts.append(text[:split_at + 1])
        text = text[split_at + 1:]
    parts.append(text)
    return parts


@app.route("/voice", methods=["GET", "POST"])
def voice():
    response = VoiceResponse()

    gather = Gather(
        input="speech",
        action="/process",
        method="POST",
        timeout=10,
        speechTimeout="auto",
        language="en-IN"
    )

    gather.say("Hi, I am your AI assistant. Ask your question.")
    response.append(gather)

    return str(response)


@app.route("/process", methods=["POST"])
def process_voice():
    response = VoiceResponse()

    user_input = request.form.get("SpeechResult", "")
    call_id = request.form.get("CallSid", "default")

    user_input = user_input.strip()

    print("\n======================")
    print("YOU:", user_input)

    if not user_input:
        response.say("Please say that again.")
        gather = Gather(input="speech", action="/process", method="POST")
        gather.say("Go ahead")
        response.append(gather)
        return str(response)

    if any(word in user_input.lower() for word in ["bye", "goodbye", "exit"]):
        response.say("Goodbye! Have a nice day.")
        response.hangup()
        return str(response)

    response.say("Let me check that for you.")

    reply = handle_query(user_input, call_id)

    print("AI:", reply)

    for part in split_text(reply):
        response.say(part)
        response.pause(length=1)

    gather = Gather(
        input="speech",
        action="/process",
        method="POST",
        timeout=10,
        speechTimeout="auto",
        language="en-IN"
    )

    gather.say("Go ahead")
    response.append(gather)

    return str(response)


if __name__ == "__main__":
    warmup_llm()
    app.run(port=5000, debug=False)