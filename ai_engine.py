from openai import OpenAI
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Create OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def generate_marketing_post(platform, offer, topic, audience, goal, emotion, length):
    prompt = f"""
You are an expert marketing copywriter.

Write a {length.lower()} {platform} post.

Offer: {offer}
Topic: {topic}
Audience: {audience}
Goal: {goal}
Desired Emotion: {emotion}

Write engaging, persuasive content with a strong hook and a call-to-action.
"""

    response = client.responses.create(
        model="gpt-5",
        input=prompt
    )

    return response.output_text