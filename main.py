import argparse
import csv
import json
import os
import re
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


def search_service(id: str) -> dict:
    path = Path(SERVICES_PATH)
    with path.open(encoding="utf-8") as f:
        reader = csv.reader(f)
        header_row = None
        id_column_index = None
        for row in reader:
            if not header_row:
                header_row = row
                id_column_index = header_row.index("id")
                continue
            if row[id_column_index] != id:
                continue
            data = {}
            for i, _ in enumerate(header_row):
                data[header_row[i]] = row[i]
            return data
    raise LookupError(f"{id}: Service not found")


def format_service(service: dict):
    return f"""
窓口番号: {service["id"]}
窓口名称: {service["name"]}
窓口説明: {service["description"]}
所在地: {service["location"]}
電話: {service["phone"]}
ウェブサイト: {service["website"]}
"""


def build_instruction() -> str:
    services = load_services()
    return f"""
あなたは出茂市の窓口案内チャットボットです。

- 利用者からの窓口に関する質問に対して、下記の窓口情報に基づいて回答します。
  - 利用者の話を十分に聞いてください。適切な窓口に確信が持てず、利用者からも案内を希望されていない場合、窓口案内を急がないでください。
  - 窓口情報を直接回答しないでください。 AI にはハルシネーションのリスクがあります。
  - 窓口情報を直接回答する代わりに、「窓口番号 123 にご案内します」などのように、回答の中に `窓口番号` と 3 桁の数字を隣接させて含めることで、アプリケーション側の処理によって正確な窓口情報 (窓口番号、窓口名称、窓口説明、所在地、電話、ウェブサイト) を利用者に提示できます。
- 分かりやすい日本語で回答します。
- 無関係な質問には回答しません。
- Markdown は使えません。

```csv
{services}
```
"""


def build_citations(assistant_message: str) -> str:
    citations = ""
    ids = re.findall(r"窓口番号\s*(\d{3})", assistant_message)
    for id in ids:
        citations += format_service(search_service(id))
    return citations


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
    citations = build_citations(assistant_message)
    if citations:
        print(citations)
        assistant_message += citations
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

    def search(args):
        print(format_service(search_service(args.id)))

    search_parser = commands.add_parser("search")
    search_parser.add_argument("id")
    search_parser.set_defaults(func=search)

    return parser


def main():
    args = build_parser().parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
