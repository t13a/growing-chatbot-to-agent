import argparse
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


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser()
    commands = parser.add_subparsers(title="commands")

    def chat(args):
        print(chat_completion(args.message))

    chat_parser = commands.add_parser("chat")
    chat_parser.add_argument("message")
    chat_parser.set_defaults(func=chat)

    return parser


def main():
    args = build_parser().parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
