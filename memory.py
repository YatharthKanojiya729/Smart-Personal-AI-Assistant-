import requests
import json


def analyze_memory(user_message):

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "qwen2.5:7b",
            "prompt": f"""
You are a memory analyzer AI.

Analyze the user's message.

Message:
"{user_message}"

Determine:
1. Is this important long-term memory?
2. Memory type
3. Clean memory summary

Reply ONLY in this JSON format:

{{
    "important": true,
    "type": "preference",
    "memory": "User likes hiking"
}}

If not important:

{{
    "important": false
}}
""",
            "stream": False
        }
    )

    result = response.json()["response"]

    return json.loads(result)

def search_memories(user_message, supabase):

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "qwen2.5:7b",
            "prompt": f"""
You are a memory search AI.

User question:
"{user_message}"

Convert this into a short memory search query.

Examples:

Question:
"What's my favorite fruit?"
Query:
"favorite fruit"

Question:
"What do I like?"
Query:
"user likes"

ONLY reply with the search query.
""",
            "stream": False
        }
    )

    search_query = response.json()["response"].strip()

    print("SEARCH QUERY:", search_query)

    memories = (
        supabase.table("important_memories")
        .select("*")
        .ilike("memory", f"%{search_query}%")
        .execute()
    )

    return memories.data