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

    data = response.json()

    try:

        current = data["current_condition"][0]

        temperature = current["temp_C"]

        description = current["weatherDesc"][0]["value"]

        humidity = current["humidity"]

        weather_summary_prompt = f"""

    You are a weather summarization system.

    Task:
    - Read the user's question about the weather.
    - Use the provided weather data (city, temperature, description, humidity).
    - Answer the user's question in a short, natural sentence.
    - Always mention the city name.
    - Include temperature in °C, weather description, and humidity percentage.
    - Keep the summary concise and human-friendly.
    - Vary the phrasing so answers don’t sound repetitive.

    Example:

    User request:
    "Is there any possible to get rain in Paris today?"

    Input:
    City: Paris
    Temperature: 22°C
    Weather: Clear sky
    Humidity: 55%

    Output:
    "No rain expected in Paris today — it's 22°C, clear skies, and 55% humidity."

    User request:
    {user_input}

    Input:
    City: {city}
    Temperature: {temperature}°C
    Weather: {description}
    Humidity: {humidity}%

    """




        summery = provider.generate(
            [
                {
                    "role":"user",
                    "content":weather_summary_prompt
                }
            ]
        ).strip()
        return summery

    except Exception as error:

        return f"Weather data not found: {error}"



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


