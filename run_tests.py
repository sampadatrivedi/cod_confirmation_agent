import csv
import os
import json


from sarvamai import SarvamAI

with open("prompt.txt", encoding="utf-8") as f:
    system_prompt = f.read()

order = {
    "customer_name": "Sampada",
    "product_name": "Karma Vitamin C Serum",
    "order_id": "KB-1042",
    "order_amount": "899",
    "discounted_amount": "799",
    "product_url": "https://karmabeauty.example/serum",
}

for key, value in order.items():
    system_prompt = system_prompt.replace("{" + key + "}", value)



client = SarvamAI(api_subscription_key=os.environ["SARVAM_API_KEY"])


def ask_sarvam(system_text, user_text):
    response = client.chat.completions(
        model="sarvam-105b-conversations",
        temperature=0.2,
        messages=[
            {"role": "system", "content": system_text},
            {"role": "user", "content": user_text},
        ],
    )
    return response.choices[0].message.content

def parse_result(raw_reply):
    start = raw_reply.find("{")
    end = raw_reply.rfind("}")
    if start == -1 or end == -1 or end < start:
        raise json.JSONDecodeError("No JSON object found", raw_reply, 0)
    result = json.loads(raw_reply[start : end + 1])
    if not isinstance(result, dict):
        raise json.JSONDecodeError("Expected a JSON object", raw_reply, 0)
    return result

def get_result(user_text):
    raw_reply = ask_sarvam(system_prompt, user_text)
    try:
        return parse_result(raw_reply)
    except (json.JSONDecodeError, TypeError):
        retry_prompt = (
            system_prompt
            + "\n\nYour previous reply was not valid JSON. "
            + "Return only the JSON object. No other text."
        )
        raw_reply = ask_sarvam(retry_prompt, user_text)
        try:
            return parse_result(raw_reply)
        except (json.JSONDecodeError, TypeError):
            print("RAW:", repr(raw_reply))
            return None


passed = 0
failed = 0

with open("test_messages.csv", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for index, row in enumerate(reader, start=1):
        customer_message = row["reply"]
        result = get_result(customer_message)

        if result is None:
            failed += 1
            print(f"{index} FAIL: could not parse JSON")
        elif (
            result.get("order_status") == row["order_status"]
            and result.get("next_step") == row["next_step"]
            and result.get("language") == row["language"]
        ):
            passed += 1
            print(f"{index} PASS")
        else:
            failed += 1
            print(
                f"{index} FAIL: expected "
                f"{row['order_status']}, {row['next_step']}, {row['language']}; "
                f"got {result.get('order_status')}, {result.get('next_step')}, "
                f"{result.get('language')}"
            )
        if result is not None:
            print(f"  Reply: {result.get('reply')}")
        print(f"Tally: {passed} passed, {failed} failed")

print(f"Done: {passed} passed, {failed} failed")
