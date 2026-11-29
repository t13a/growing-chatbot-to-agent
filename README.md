# チャットボットをエージェントに育てよう

本資料は筆者 ([Tatsuya Kitagawa](https://t13a.com/)) の自己学習資料です。

Python を用いて CLI 形式の簡易的なチャットボットを構築した後、段階的に Microsoft Foundry を活用したエージェントに成長させていきます。

## 前提条件

本資料の実行には下記のソフトウェアが導入済みであることを前提としています。

- [uv](https://docs.astral.sh/uv/) >=0.13

## 使い方

環境変数の値は、使用する Microsoft Foundry リソースおよびデプロイされたモデルの情報に基づいて設定してください。

```console
$ export OPENAI_URL='https://<YOUR_RESOURCE_NAME>.openai.azure.com/openai/deployments/<YOUR_DEPLOYMENT_NAME>/chat/completions?api-version=2024-06-01'
$ export OPENAI_API_KEY='<YOUR_API_KEY>'
$ uv run main.py chat 'しりとりをしましょう。りんご。'
```

任意のメッセージに対するモデルからの応答がストリーミング出力されます。

```
ごま。次は「ま」です。
```

出力時に会話履歴が `messages.json` に保存されます。

```json
[
  {
    "role": "system",
    "content": "\nAssistant is a large language model trained by OpenAI.\n"
  },
  {
    "role": "user",
    "content": "しりとりをしましょう。りんご。"
  },
  {
    "annotations": [],
    "content": "ごま。次は「ま」です。",
    "refusal": null,
    "role": "assistant"
  }
]
```

次回実行時に会話履歴が読み込まれ、文脈に応じた応答が出力されます。

```console
$ uv run main.py chat 'らっこ。'
```

```
あっ、「ごま」の次は「ま」からだよ。「らっこ」は「ら」からだから、もう一度「ま」からどうぞ！
```

会話履歴を消去したい場合は `messages.json` を削除してください。

## 参考資料

- [Work with chat completion models - Microsoft Foundry | Microsoft Learn](https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/chatgpt)
- [Microsoft Foundry REST Reference - Azure OpenAI - Chat | Microsoft Learn](https://learn.microsoft.com/en-us/rest/api/microsoft-foundry/azureopenai/chat#create-chat-completion)
- [Create completion | OpenAI API Reference](https://developers.openai.com/api/reference/resources/completions/methods/create)
