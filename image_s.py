from fastapi import FastAPI
import google.generativeai as genai
import os
from typing import Dict

# Initialize FastAPI
app = FastAPI()

# Configure Gemini API
genai.configure(api_key="AIzaSyCRLYu85cufu0JY2qMMH4rwZxFu9JhA-vQ")

# Load model
model = genai.GenerativeModel("gemini-1.5-flash")

# Hardcoded image path
IMAGE_PATH = "/home/rgukt-basar/Downloads/my_krish.jpeg"

@app.get("/song-from-image")
async def generate_song() -> Dict:
    # Prompt for Gemini
    prompt = "Write a creative telugu just 2 lines song (with verses and chorus) inspired by this image."

    # Read image and send to Gemini
    with open(IMAGE_PATH, "rb") as img_file:
        response = model.generate_content([
            prompt,
            {"mime_type": "image/jpeg", "data": img_file.read()}
        ])

    # Extract song text
    song = response.text if response else "Couldn't generate a song from the image."

    return {"image": IMAGE_PATH, "song": song}

