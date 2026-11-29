import json
import os
import urllib.request

OPENAI_URL = os.environ["OPENAI_URL"]
OPENAI_API_KEY = os.environ["OPENAI_API_KEY"]

INSTRUCTION = """
Assistant is a large language model trained by OpenAI.
"""


def chat_completion(user_message: str) -> str:
    req = urllib.request.Request(
        url=OPENAI_URL,
        data=json.dumps(
            {
                "messages": [
                    {"role": "system", "content": INSTRUCTION},
                    {"role": "user", "content": user_message},
                ],
            }
        ).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {OPENAI_API_KEY}",
        },
        method="POST",
    )
    with urllib.request.urlopen(req) as res:
        body = res.read().decode("utf-8")
        assistant_message = json.loads(body)["choices"][0]["message"]["content"]
        return assistant_message


def main():
    print(chat_completion("Hello from growing-chatbot-to-agent!"))


if __name__ == "__main__":
    main()
