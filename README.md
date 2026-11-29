# Artisan Marketplace — AI Listing Generator

Desktop tool that turns a product photo into a ready-to-use marketplace listing: a BLIP-2 vision model captions the image, then Gemini expands that caption into a vivid, artisan-style product description.

## How it works

1. Select a product image in the desktop dashboard (Tkinter GUI, with MongoDB-backed login/signup)
2. BLIP-2 (`Salesforce/blip2-opt-2.7b`) generates a short caption
3. Gemini expands the caption into a multi-sentence description covering colors, textures, materials, and mood
4. Caption + description are saved to MongoDB and to `captions.json`

## Tech stack

- Python, Tkinter (desktop GUI)
- BLIP-2 (Hugging Face Transformers) for image captioning
- Gemini API for description generation
- MongoDB for users and uploads
- Also includes a customer-segmentation notebook (`Mall_Customer_Segmentation_RFM_KMeans.ipynb`) exploring RFM + K-Means clustering

## Setup

```bash
pip install -r requirements.txt
export HUGGINGFACE_TOKEN=your_hf_token
export GENIE_API_KEY=your_gemini_key
python artisan_marketplace_ai.py
```

Demo login: `admin` / `123456789` (created automatically on first run).
