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
$ uv run main.py
```

固定メッセージに対するモデルからの応答が出力されます。

```
Hello! 👋 What would you like to build or explore with your chatbot-to-agent project?
```

## 参考資料

- [Work with chat completion models - Microsoft Foundry | Microsoft Learn](https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/chatgpt)
- [Microsoft Foundry REST Reference - Azure OpenAI - Chat | Microsoft Learn](https://learn.microsoft.com/en-us/rest/api/microsoft-foundry/azureopenai/chat#create-chat-completion)
- [Create completion | OpenAI API Reference](https://developers.openai.com/api/reference/resources/completions/methods/create)
