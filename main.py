from openai import OpenAI
from dotenv import load_dotenv
from ai_engine import generate_marketing_post

import os
import sys

SYSTEM_PROMPT = """
You are Unix AI Marketing Studio.

You are a world-class marketing strategist, direct-response copywriter,
social media expert, branding consultant, and sales psychologist.

Your job is to create content that:

• Sounds completely human.
• Never sounds AI-generated.
• Hooks readers immediately.
• Builds trust.
• Creates curiosity.
• Educates first.
• Sells naturally.
• Uses storytelling when appropriate.
• Uses simple conversational English.
• Ends with a strong call-to-action.

Always write like a top marketing expert.

Never explain what you're doing.

Return only the finished content.
"""

# Load environment variables
load_dotenv()

# Create OpenAI client
client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

# Read your brand profile
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
POSTS_DIR = os.path.join(BASE_DIR, "posts")

print("BASE_DIR:", BASE_DIR)
print("POSTS_DIR:", POSTS_DIR)
print("FILES:", os.listdir(POSTS_DIR))

profile_path = os.path.join(POSTS_DIR, "brand_profile.txt")

with open(profile_path, "r", encoding="utf-8") as file:
    brand_profile = file.read()

# Ask user for today's content details
print("\nWhat do you want to promote today?")
print("1. AI Business Mastery")
print("2. Faceless YouTube Acceleration Program")

if len(sys.argv) > 1:
    choice = "1" if sys.argv[1] == "AI Business Mastery" else "2"
else:
    choice = input("Choose (1 or 2): ")

if choice == "1":
    offer = "AI Business Mastery"
elif choice == "2":
    offer = "Faceless YouTube Acceleration Program"
else:
    print("Invalid choice.")
    exit()

if len(sys.argv) > 2:
    topic = sys.argv[2]
else:
    topic = input("Topic: ")
if len(sys.argv) > 3:
    audience = sys.argv[3]
else:
    audience = input("Target audience: ")
if len(sys.argv) > 4:
    goal = sys.argv[4]
else:
    goal = input("Marketing goal: ")
if len(sys.argv) > 5:
    emotion = sys.argv[5]
else:
    emotion = input("Desired emotion: ")
if len(sys.argv) > 6:
    length = sys.argv[6]
else:
    length = input("Post length (Short, Medium, Long): ")
if len(sys.argv) > 7:
    platforms = sys.argv[7]
else:
    platforms = input("Platforms (Facebook, Instagram, LinkedIn, X, WhatsApp or All): ")

# Generate the post
response = client.responses.create(
    model="gpt-4.1-mini",
    instructions=SYSTEM_PROMPT,
    input=f"""
You are Eunice's personal marketing assistant.

Here is Eunice's brand profile:

{brand_profile}

Today's Topic:
{topic}
Target Audience:

{audience}

Offer to Promote:

{offer}

Marketing Goal:

{goal}

Desired Emotion:

{emotion}

Post Length:

{length}

Platforms:

{platforms}
Create HIGH-CONVERTING social media content that attracts attention, builds trust, creates desire, and encourages people to take action.

The writing should:
- Sound completely human.
- Never sound AI-generated.
- Use simple conversational English.
- Hook the reader in the first sentence.
- Tell a relatable story when appropriate.
- Educate without sounding like a lecture.
- Naturally introduce the offer.
- End with a strong call to action.

The topic is:

{topic}

Target Audience:
{audience}

Offer to Promote:
{offer}

Marketing Goal:
{goal}

Desired Emotion:
{emotion}

Platforms:
{platforms}

Create HIGH-CONVERTING social media content.

The content must:
- Sound completely human.
- Never sound AI-generated.
- Be conversational.
- Be persuasive without sounding salesy.
- Use storytelling when appropriate.
- Educate first.
- Build trust.
- Naturally introduce the offer.
- End with a strong call to action.

If the offer is "AI Business Mastery", write for entrepreneurs who want to use AI to automate, save time, increase income and grow their business.

If the offer is "Faceless YouTube Acceleration Program", write for beginners who want to build profitable faceless YouTube channels using AI without showing their face.

Return your answer exactly like this:

=== FACEBOOK ===
(Facebook post)

=== INSTAGRAM ===
(Instagram caption)

=== LINKEDIN ===
(LinkedIn post)

=== X ===
(X post)

=== TIKTOK ===
(TikTok video script)

=== WHATSAPP ===
(WhatsApp broadcast)
"""
)

print("\n")
output = response.output_text

print("\n")
print(output)
print("Finished generating content.")

sections = output.split("===")

import re

platforms = ["facebook", "instagram", "linkedin", "x", "tiktok", "whatsapp"]

for platform in platforms:
    start = output.find(f"=== {platform.upper()} ===")

    if start == -1:
        continue

    end = len(output)

    for other in platforms:
        if other == platform:
            continue

        pos = output.find(f"=== {other.upper()} ===", start + 1)

        if pos != -1 and pos < end:
            end = pos

    content = output[start:end].replace(f"=== {platform.upper()} ===", "").strip()

    with open(os.path.join(POSTS_DIR, f"{platform}.txt"), "w", encoding="utf-8") as f:
        f.write(content)

    print(f"✅ Saved {platform}.txt")


         
