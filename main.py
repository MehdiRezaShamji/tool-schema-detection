import os
import requests
from dotenv import load_dotenv
import json

load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

conversation = []

city = ["mumbai", "delhi", "najaf"]


def get_weather(city: str) -> str:
    """Use this function to get the weather of cities
    both the input and output are strings
    """
    if city == "mumbai":
        return f"The weather in Mumbai is sunny and 72°F"
    if city == "delhi":
        return f"The weather in Delhi is sunny and 72°F"
    if city == "najaf":
        return f"The weather in Najaf is sunny and 72°F"


tool_schema = {
    "type": "function",
    "function": {
        "name": "get_weather",
        "description": "Use this function to get the weather of cities both the input and output are strings",
        "parameters": {
            "type": "object",
            "properties": {
                "city": {
                    "type": "string",
                    "discription": "Name of the cities will be here.",
                }
            },
            "required": ["city"],
        },
    },
}


def main_loop():
    print("type 'quit' to exit")
    while True:
        query = input("You: ")
        if query == "quit":
            print("Goodbye")
            break
        else:
            conversation.append({"role": "user", "content": query})
            response = requests.post(
                url="https://api.groq.com/openai/v1/chat/completions",
                headers={"Authorization": "Bearer " + api_key},
                json={
                    "model": "llama-3.3-70b-versatile",
                    "messages": conversation,
                    "tools": [tool_schema],
                },
            )
            if response.status_code == 200:
                parse = response.json()
                message = parse["choices"][0]["message"]
                conversation.append(message)
                if message.get("tool_calls"):
                    args = message["tool_calls"][0]["function"]["arguments"]
                    parsed_dict = json.loads(args)
                    city_value = parsed_dict["city"]

                    print(get_weather(city_value.lower()))
                else:
                    print(parse["choices"][0]["message"]["content"])

            else:
                print("Status Issue")


main_loop()
