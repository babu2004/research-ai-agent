from ollama import chat
import re
from tools import calculator, get_time, get_weather,classify_intent
from research_tool import extract_research_topic,research_topic
from memory_tools import load_memory, save_memory, show_memory, answer_from_memory, retrieve_relevant_memory

model = "qwen2.5-coder:3b"

print("\n=== Autonomous Research AI Assistant ===\n")
print("Type 'exit' to quit.\n")


# CONVERSATION MEMORY

conversation_history = [
    {
        "role": "system",
        "content": (
            "You are a helpful AI Engineering mentor. "
            "Explain concepts clearly and practically."
        )
    }
]



# MAIN LOOP


while True:

    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("\nGoodbye!\n")
        break

    user_lower = user_input.lower()

    print("\n" + "=" * 50)

    intent = classify_intent(user_input)

    print(f"\n[Detected Intent]: {intent}")

    # =========================
    # CALCULATOR TOOL
    # =========================

    if intent == "calculator":

        expression = re.sub(r"[^0-9+\-*/().% ]", "", user_input)

        print("\n[Using Calculator Tool]")

        tool_result = calculator(expression)

        print("\nTool Result:")
        print(tool_result)
        
    # =========================
    # TIME TOOL
    # =========================

    elif intent == "time":

        print("\n[Using Time Tool]")

        current_time = get_time()

        print("\nCurrent Time:")
        print(current_time)


    # =========================
    # WEATHER TOOL
    # =========================

    elif intent == "weather":

        print("\n[Using Weather Tool]")

        city = input("Enter city: ")

        weather_result = get_weather(city)

        print("\nWeather Info:")
        print(weather_result)

    #========================
    # HISTORY TOOL
    #========================

    elif intent == "memory":
        print("\n[Using Memory Tool]")
        memory_output = show_memory()
        print("\nSaved Research Topics: ")
        print(memory_output)

    # =========================
    # RESEARCH TOOL
    # =========================        

    elif intent == "research":

        print("\n[Using Research Workflow]")

        topic= extract_research_topic(user_input)
        research_data =  research_topic(topic)
        
       
        if research_data:
            print("\nStructured Research Report:\n")

            formatted_report = ""

            formatted_report += f"# {research_data['title']}\n\n"

            formatted_report += "## Overview\n"
            formatted_report += f"{research_data['overview']}\n\n"

            formatted_report += "## Key Concepts\n"

            for concept in research_data["key_concepts"]:
                formatted_report += f"- {concept}\n"
                
            formatted_report+="## Applications\n"

            for app in research_data["applications"]:
                formatted_report += f"- {app}\n"
            formatted_report += "## Future Trends\n"

            for trend in research_data["future_trends"]:
                formatted_report += f"-{trend}\n"

            formatted_report += "\n## Sources\n\n"

            for source in research_data["sources"]:

                formatted_report += f"- {source}\n"
            
        # saveing report to memory
        memory = load_memory()
        memory.append(research_data)
        save_memory(memory)
        print("\n Research saved to memory. \n")

        # SAVE REPORT

        filename = f"reports/{topic.replace(' ', '_')}_report.md"

        with open(filename, "w", encoding="utf-8") as file:

            file.write(formatted_report)

        print(f"\nReport saved as: {filename}")



    # =========================
    # NORMAL CHAT
    # =========================

    else:

        print("\n[Checking Memory...]")

        memory_results = retrieve_relevant_memory(user_input)

        if memory_results:

            print("[Using Memory Context]")

            answer = answer_from_memory(user_input)

            print("\nMemory Based Answer:\n")
            print(answer)

            print("\n" + "=" * 50)

        else:
            print("[Nothing relavent in the Memory]\n")
            conversation_history.append(
                {
                    "role": "user",
                    "content": user_input
                }
            )

            print("[Using AI Chat]")

            assistant_response = chat(
                model=model,
                messages=conversation_history
            )

            assistant_text = assistant_response["message"]["content"]

            conversation_history.append(
                {
                    "role": "assistant",
                    "content": assistant_text
                }
            )

            print("\nAI Response:\n")
            print(assistant_text)
            print("\n" + "=" * 50)