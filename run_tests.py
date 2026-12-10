import csv
import os

from sarvamai import SarvamAI

with open("prompt.txt", encoding="utf-8") as f:
    system_prompt = f.read()

with open("test_messages.csv", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    first_message = next(reader)["message"]

client = SarvamAI(api_subscription_key=os.environ["SARVAM_API_KEY"])

response = client.chat.completions(
    model="sarvam-105b-conversations",
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": first_message},
    ],
)

print(response.choices[0].message.content)
