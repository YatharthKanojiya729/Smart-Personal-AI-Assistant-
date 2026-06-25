from datetime import datetime

from brain.intent_engine import process_command
from brain.memory import analyze_memory, search_memories
from brain.llm import ask_ai


def route_request(user_message, supabase):

    # =========================
    # 1. ACTION / TOOL CALLS
    # =========================

    intent_response = process_command(user_message)

    if intent_response:

        return {
            "type": "action",
            "reply": intent_response
        }

    # =========================
    # 2. SEARCH RELEVANT MEMORIES
    # =========================

    relevant_memories = search_memories(user_message, supabase)

    relevant_memory_text = ""

    for memory in relevant_memories:

        relevant_memory_text += f"""
{memory['memory']}
"""

    # =========================
    # 3. FETCH RECENT CHATS
    # =========================

    old_memories = (
        supabase.table("memories")
        .select("*")
        .order("id", desc=True)
        .limit(5)
        .execute()
    )

    memory_text = ""

    for memory in old_memories.data:

        memory_text += f"""
User: {memory['user_message']}
Jarvis: {memory['jarvis_reply']}
"""

    # =========================
    # 4. CURRENT SYSTEM TIME
    # =========================

    current_time = datetime.now().strftime("%H:%M")

    # =========================
    # 5. MAIN AI PROMPT
    # =========================

    prompt = f"""
You are Jarvis, a futuristic AI assistant created by Yatharth.

Never mention Qwen, Alibaba, language model, or AI model.

Your personality:
- Smart
- Calm
- Futuristic
- Helpful
- Human-like

Always behave like Jarvis.

Current time:
{current_time}

Previous conversation:
{memory_text}

Relevant memories:
{relevant_memory_text}

Current user message:
{user_message}

Jarvis:
"""

    ai_reply = ask_ai(prompt)

    print("USER:", user_message)
    print("JARVIS:", ai_reply)

    # =========================
    # 6. SAVE CHAT HISTORY
    # =========================

    supabase.table("memories").insert({
        "user_message": user_message,
        "jarvis_reply": ai_reply
    }).execute()

    # =========================
    # 7. ANALYZE IMPORTANT MEMORY
    # =========================

    memory_result = analyze_memory(user_message)

    print(memory_result)

    if memory_result["important"]:

        supabase.table("important_memories").insert({
            "memory": memory_result["memory"],
            "type": memory_result["type"]
        }).execute()

        print("Important memory saved")

    # =========================
    # 8. FINAL RESPONSE
    # =========================

    return {
        "type": "chat",
        "reply": ai_reply
    }