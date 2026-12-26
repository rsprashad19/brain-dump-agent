import os
from dotenv import load_dotenv
from sarvamai import SarvamAI

load_dotenv()  # reads SARVAM_API_KEY from .env

api_key = os.environ.get("SARVAM_API_KEY")
if not api_key:
    raise ValueError("SARVAM_API_KEY is missing from your .env file.")

client = SarvamAI(api_subscription_key=api_key)

brain_dump = (
    "I need to finish my hackathon Day 1 setup, reply to my friend's message, "
    "clean my desk, and figure out how to submit on the leaderboard tonight."
)

response = client.chat.completions_v2(
    model="sarvam-105b",
    messages=[
        {
            "role": "system",
            "content": (
                "Turn the user's messy brain dump into valid JSON with: "
                "'top_task', 'tasks' (list of {'task', 'first_5_min_step'}), "
                "and 'short_nudge'. Keep it concise."
            ),
        },
        {"role": "user", "content": brain_dump},
    ],
    reasoning_effort="low",  # keeps replies fast & saves output tokens
    max_tokens=1500,
)

print(response.choices[0].message.content)