# AI Tutor Persona Builder

A simple Streamlit web-app prototype for the project **AI Tutor Persona Builder for First-Year Programming Courses**.

## Features
- Select learner level and programming language.
- Choose an explanation style.
- Hints-first mode to encourage learning.
- Demo mode works without an API key.
- Optional AI mode using the OpenAI API.

## Run locally
1. Install Python 3.10 or newer.
2. Open a terminal in this folder.
3. Install packages:
   `pip install -r requirements.txt`
4. Start the app:
   `streamlit run app.py`

## Enable AI responses
Set your API key as an environment variable before starting Streamlit.

Windows PowerShell:
`$env:OPENAI_API_KEY="your_api_key_here"`

macOS/Linux:
`export OPENAI_API_KEY="your_api_key_here"`

Then run:
`streamlit run app.py`

Never paste an API key into a public repository or share it in screenshots.

Without an API key, the app runs in demo mode so you can test the interface.
