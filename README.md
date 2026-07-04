# Tool Schema and Detection

A Python command-line chatbot that demonstrates LLM tool detection using a function schema. The model decides when to invoke a weather tool based on the user's request and returns structured arguments for execution.

## Features

* Multi-turn conversations
* Function tool schema
* Automatic tool detection
* JSON argument parsing
* Weather tool simulation
* Groq API integration

## Installation

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```env
GROQ_API_KEY=your_api_key_here
```

## Run

```bash
python main.py
```

Type `quit` to exit.

## Tech Stack

* Python
* Requests
* python-dotenv
* JSON
* Groq API

## Example

```text
You: What's the weather in Mumbai?
The weather in Mumbai is sunny and 72°F

You: What's the weather in Najaf?
The weather in Najaf is sunny and 72°F
```
