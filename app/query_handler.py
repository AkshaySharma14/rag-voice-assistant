import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from app.ai_engine import process


def handle_query(query, call_id):
    if not query or not query.strip():
        return "Please say that again."

    return process(query.strip(), call_id)