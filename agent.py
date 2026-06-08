import re
from config import provider
from tools import calculator, get_time, get_weather, classify_intent
from research_tool import extract_research_topic, research_topic
from memory_tools import (
    load_memory,
    save_memory,
    show_memory,
    answer_from_memory,
    retrieve_relevant_memory
)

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


def run_agent(user_input):


    intent = classify_intent(user_input)

    # calculator

    if intent == "calculator":

        expression = re.sub(r"[^0-9+\-*/().% ]", "", user_input)

        print("\n[Using Calculator Tool]")

        tool_result = calculator(expression)

        print("\nTool Result:")
        return tool_result,None

    # weather tool

    elif intent == "weather":
        print("\n[Using Weather Tool]")

        weather_result = get_weather(user_input)

        print("\nWeather Info:")
        return weather_result,None

    # Time tool

    elif intent == "time":

        print("\n[Using Time Tool]")

        current_time = get_time()

        print("\nCurrent Time:")
        return current_time,None

    # HISTORY TOOL

    elif intent == "memory":
        print("\n[Using Memory Tool]")
        memory_output = show_memory()
        print("\nSaved Research Topics: ")
        return memory_output,None

    # RESEARCH TOOL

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
        return formatted_report, filename

    else:
           

       
            conversation_history.append(
                {
                    "role": "user",
                    "content": user_input
                }
            )

            print("[Using AI Chat]")

            assistant_text = provider.generate(conversation_history)

            conversation_history.append(
                {
                    "role": "assistant",
                    "content": assistant_text
                }
            )

            print("\nAI Response:\n")
            print(conversation_history)
            return assistant_text,None
            

    

