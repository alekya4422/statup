# AI-Powered Sports Quiz Generation Agent

This project builds a Streamlit app that generates sports quizzes using a retrieval-augmented workflow.

## Setup

1. Create a virtual environment and activate it.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Copy `.env.example` to `.env` and add an OpenAI API key if you want live LLM generation.
4. Run the app:
   ```bash
   streamlit run app.py
   ```

## Features

- Sport and difficulty selection
- Local sports knowledge retrieval via ChromaDB
- Optional live web search context
- Quiz generation with grounded explanations
