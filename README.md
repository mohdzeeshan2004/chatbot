# ✦ Claude Chat — Streamlit Chatbot

A sleek, dark-themed chatbot UI built with **Streamlit** and the **Anthropic Claude API**.

## Features
- 💬 Multi-turn conversation with full message history
- 🎨 Custom dark UI with smooth animations
- ⚙️ Configurable model, system prompt, and max tokens from the sidebar
- 🔑 Secure API key entry (password field, never stored)
- 🗑️ One-click conversation reset
- ⚠️ Graceful error handling (auth errors, rate limits, etc.)

## Quick Start

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the app
```bash
streamlit run app.py
```

### 3. Open in browser
Streamlit will open `http://localhost:8501` automatically.

### 4. Add your API key
Paste your Anthropic API key into the sidebar field — get one at [console.anthropic.com](https://console.anthropic.com).

## Project structure
```
chatbot/
├── app.py            # Main Streamlit app
├── requirements.txt  # Python dependencies
└── README.md         # This file
```

## Customisation tips
- **System prompt** — change it in the sidebar to give Claude a persona or specific instructions
- **Model** — switch between Sonnet (smarter) and Haiku (faster/cheaper)
- **Max tokens** — controls the maximum length of each response
