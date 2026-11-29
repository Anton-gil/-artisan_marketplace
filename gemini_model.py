import os
import google.generativeai as genai

# Configure your Gemini API key via environment variable (never hardcode it)
genai.configure(api_key=os.environ["GEMINI_API_KEY"])

# List available models
models = genai.list_models()
for m in models:
    print(m.name, "-", getattr(m, "capabilities", []))
