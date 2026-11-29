# チャットボットをエージェントに育てよう

本資料は筆者 ([Tatsuya Kitagawa](https://t13a.com/)) の自己学習資料です。

Python を用いて CLI 形式の簡易的なチャットボットを構築した後、段階的に Microsoft Foundry を活用したエージェントに成長させていきます。

## 前提条件

本資料の実行には下記のソフトウェアが導入済みであることを前提としています。

- [uv](https://docs.astral.sh/uv/) >=0.13

## 使い方

### 初期設定

モデル呼び出しのための環境変数を設定します。値は使用する Microsoft Foundry リソースおよびデプロイされたモデルに合わせてください。

```console
$ export OPENAI_URL='https://<YOUR_RESOURCE_NAME>.openai.azure.com/openai/deployments/<YOUR_DEPLOYMENT_NAME>/chat/completions?api-version=2024-06-01'
$ export OPENAI_API_KEY='<YOUR_API_KEY>'
```

### チャットボットと会話する

市民サービスに関する質問を送ると、窓口の情報が提示されます。

```
$ uv run main.py chat '児童手当はどこで申請できますか？'
児童手当は、市役所本庁舎2階（中央区本町1-1-1）で申請できます。出生・転入の日から15日以内に申請してください。電話：000-154-1011
https://www.city.demoshi.example.com/kosodate/teate/s01.html
```

会話履歴は `messages.json` に保存されます。

````json
[
  {
    "role": "system",
    "content": "\nあなたは出茂市の窓口案内チャットボットです。\n\n- 利用者からの窓口に関する質問に対して、下記の窓口情報に基づいて回答します。\n- 分かりやすい日本語で回答します。\n- 無関係な質問には回答しません。\n- Markdown は使えません。\n\n```csv\n(services.csv の内容)\n```\n"
  },
  {
    "role": "user",
    "content": "児童手当はどこで申請できますか？"
  },
  {
    "role": "assistant",
    "content": "児童手当は、市役所本庁舎2階（中央区本町1-1-1）で申請できます。出生・転入の日から15日以内に申請してください。電話：000-154-1011\nhttps://www.city.demoshi.example.com/kosodate/teate/s01.html"
  }
]
````

会話履歴は次回実行時に読み込まれ、文脈を踏まえた会話が可能です。

```console
$ uv run main.py chat 'さっきの窓口をもう一度教えてください。'
児童手当の申請窓口は、市役所本庁舎2階（中央区本町1-1-1）です。電話は000-154-1011です。
```

### 新しい会話を始める

前回の会話で作成された `messages.json` を削除してください。

### 窓口情報を検索する

`search` サブコマンドに窓口番号を指定します。

```console
$ uv run main.py search 123

窓口番号: 123
窓口名称: 児童扶養手当
窓口説明: ひとり親家庭などのお子さんを養育している方に、所得に応じて支給します。
所在地: 中央区本町1-1-1 市役所本庁舎2階
電話: 000-154-1022
ウェブサイト: https://www.city.demoshi.example.com/kosodate/teate/s02.html

```

## 参考資料

- [Work with chat completion models - Microsoft Foundry | Microsoft Learn](https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/chatgpt)
- [Microsoft Foundry REST Reference - Azure OpenAI - Chat | Microsoft Learn](https://learn.microsoft.com/en-us/rest/api/microsoft-foundry/azureopenai/chat#create-chat-completion)
- [Create completion | OpenAI API Reference](https://developers.openai.com/api/reference/resources/completions/methods/create)

```

```
