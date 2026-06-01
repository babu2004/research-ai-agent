import json
import re
from ollama import chat
model = 'qwen2.5-coder:3b'


#=================
# MEMORY FUNCTIONS
#=================

def load_memory():

    try:
        with open("memory.json", "r", encoding="utf-8") as file:
            return json.load(file)

    except Exception as error:
        print(f"Loading memory failed: {error}")
        return []

def save_memory(memory_data):

    try:
        with open("memory.json", "w", encoding="utf-8") as file:
            json.dump(memory_data, file, indent=4)

    except Exception as error:
        print(f"Failed to save memory: {error}")



def show_memory():

    memory = load_memory()

    if not memory:
        return "\nNo memory found.\n"

    output = ""

    for index, item in enumerate(memory, start=1):
        output += f"\n{index}. {item['title']}"

    return output


#=================
# RAG Functions
#=================

def retrieve_relevant_memory(query):

    memory = load_memory()
    query = re.sub(r"[^\w\s]", "", query.lower())
    STOP_WORDS = {
    "what",
    "is",
    "are",
    "the",
    "a",
    "an",
    "tell",
    "me",
    "about",
    "explain"}
    query_words = [word.lower() for word in query.lower().split() if word not in STOP_WORDS]
    
    best_match = None
    best_score = 0

    for item in memory:
        searchable_text = json.dumps(item).lower()

        score = 0

        for word in query_words:
            if word in searchable_text:
                score += 1

    if score > best_score:
        best_score = score
        best_match = item

    if best_match:
        return[best_match]
    
    print()
    return[]

def answer_from_memory(user_question):


    retrieved = retrieve_relevant_memory(user_question)

    if not retrieved:
        return "No relevent Memory found."
    
    context = json.dumps(retrieved,indent=2)
    rag_prompt = f"""
    You are a helpful AI assistant. Answer the user's question using ONLY the provided memory context.

    Memory Context:
    {context}

    User Question:
    {user_question}"""

    response = chat(
        model=model,
        messages=[
            {
                "role":"user",
                "content":rag_prompt
            }
        ]
    )
    return response["message"]["content"]