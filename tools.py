import datetime
import requests
from config import provider

# calculator



def calculator(expression):
    try:
        result = eval(expression)
        return f"Result: {result}"
    except Exception as error:
        return f"Error: {error}"
    
# time

def get_time():
    current_time = datetime.datetime.now()
    return current_time.strftime("%I:%M %p")

# weather


def get_weather(user_input):

    extraction_prompt = f"""

        you are a city extraction system.

        Extract only the city name from the user's request.

        Rules:
        - Return only the city name
        - No explanation
        - No extra text

        Examples:

        User: find hotels in Paris
        City: Paris

        User: weather forecast for New York
        City: New York

        User: cheap flights to Tokyo
        City: Tokyo

        User: give the weather details in tirunelveli
        City: tirunelveli


        user request:
        {user_input}

        """


    city =     provider.generate(
    [
        {
            "role": "user",
            "content": extraction_prompt
        }
    ]
).strip()

    url = f"https://wttr.in/{city}?format=j1"
    response = requests.get(url)
    
    # Get the raw text payload directly to send into the prompt
    raw_weather_json = response.text

    try:
        weather_reporter_prompt = f"""
You are an enthusiastic, professional live television weather reporter. 

Task:
- Read the provided raw JSON weather data payload.
- Directly answer the user's specific question about the weather using the data.
- Deliver your forecast in a lively, natural, human-friendly style, just like a news reporter on TV.
- Always explicitly state the city name.
- Naturally weave in the current temperature (°C), live outdoor description, and humidity details into your broadcast sentence.
- If relevant to the user's question, you can scan the "weather" forecast list inside the data to give brief updates on daily high/low temperatures.

Raw Weather Data Payload:
{raw_weather_json}

User Request:
"{user_input}"

Output Rule:
- Output ONLY your spoken broadcast line. 
- Do not include conversational introduction fluff (like "Here is your report:") or markdown tags outside the sentence.
"""

        summary = provider.generate(
            [
                {
                    "role": "user",
                    "content": weather_reporter_prompt
                }
            ]
        ).strip()
        
        # Clean up any stray quotes the model might add out of habit
        return summary.strip('"')

    except Exception as e:
        return f"I'm sorry, I encountered an issue updating the weather for {city} right now."





# intent   

def classify_intent(user_input):

    classification_prompt = f"""
    You are an advanced intent classification system. Your job is to classify the user's request into EXACTLY ONE category from the list below.

    Available Categories:
    - calculator (For mathematical equations, basic arithmetic, or number solving)
    - weather (For checking temperature, rain, or forecasts)
    - time (For asking the current time, date, or time zones)
    - research (ONLY use this when the user explicitly asks to "generate a report", "write a research paper", or uses the command word "research")
    - chat (For general knowledge, definitions, history questions, casual talk, or translation requests)
    - memory (For when the user asks about saved research or memory)

    Examples for Guidance:
    User: "research machine learning" -> research
    User: "can you generate a research report on solar panels" -> research
    User: "what are the alphabets in tamil" -> chat
    User: "tell me a joke" -> chat
    User: "what is 45 * 2" -> calculator
    User: "is it raining today" -> weather
    User: "retrive the memory" -> memory
    user: "show the saved memory" -> memory 


    Rules:
    1. Respond with ONLY the single lowercase category word from the list.
    2. Absolutely no markdown code blocks, punctuation, or extra explanations.

    User request:
    {user_input}
    """


    intent =     provider.generate(
    [
        {
            "role": "user",
            "content": classification_prompt
        }
    ]
    ).strip().lower()


    return intent


