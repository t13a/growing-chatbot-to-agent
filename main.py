import argparse
import json
import os
import urllib.request
from pathlib import Path

OPENAI_URL = os.environ["OPENAI_URL"]
OPENAI_API_KEY = os.environ["OPENAI_API_KEY"]

MESSAGES_PATH = "messages.json"
SERVICES_PATH = "services.csv"


def load_messages(default: list[object]) -> list[object]:
    path = Path(MESSAGES_PATH)
    if path.exists():
        with path.open(encoding="utf-8") as f:
            return json.load(f)
    else:
        return default


def save_messages(messages):
    path = Path(MESSAGES_PATH)
    with path.open(mode="w", encoding="utf-8") as f:
        return json.dump(messages, f, ensure_ascii=False, indent=2)


def load_services() -> str:
    path = Path(SERVICES_PATH)
    with path.open(encoding="utf-8") as f:
        return f.read()


def build_instruction() -> str:
    services = load_services()
    return f"""
あなたは出茂市の窓口案内チャットボットです。

- 利用者からの窓口に関する質問に対して、下記の窓口情報に基づいて回答します。
- 分かりやすい日本語で回答します。
- 無関係な質問には回答しません。
- Markdown は使えません。

```csv
{services}
```
"""


def chat_completion(user_message: str) -> None:
    messages = load_messages([{"role": "system", "content": build_instruction()}])
    messages.append({"role": "user", "content": user_message})
    req = urllib.request.Request(
        url=OPENAI_URL,
        data=json.dumps(
            {
                "messages": messages,
                "stream": True,
            }
        ).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {OPENAI_API_KEY}",
        },
        method="POST",
    )
    assistant_message = ""
    with urllib.request.urlopen(req) as res:
        for line in res:
            decoded_line = line.decode("utf-8").strip()
            if not decoded_line or not decoded_line.startswith("data: "):
                continue
            data = decoded_line.removeprefix("data: ")
            if data == "[DONE]":
                break
            chunk = json.loads(data)
            try:
                delta = chunk["choices"][0]["delta"]["content"]
            except (KeyError, IndexError, TypeError):
                continue
            assistant_message += delta
            print(delta, end="", flush=True)
        print(flush=True)
    messages.append({"role": "assistant", "content": assistant_message})
    save_messages(messages)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser()
    commands = parser.add_subparsers(title="commands")

    def chat(args):
        chat_completion(args.message)

    chat_parser = commands.add_parser("chat")
    chat_parser.add_argument("message")
    chat_parser.set_defaults(func=chat)

    return parser


def main():
    args = build_parser().parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
