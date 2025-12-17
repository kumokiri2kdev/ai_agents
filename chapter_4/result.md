# Amazon Bedrockで利用可能なモデルプロバイダー

Amazon Bedrockは、さまざまなAI企業が提供する高性能な基盤モデル（Foundation Models）にアクセスできる、フルマネージド型のサービスです。

## 主要なモデルプロバイダー

Amazon Bedrockでは、以下のような業界をリードする企業のモデルを利用できます：

### 1. **AI21 Labs**
- Jurassic シリーズ
- Jamba 1.5 Large
- Jamba 1.5 Mini

### 2. **Anthropic**
- Claude 3 Haiku
- Claude 3 Sonnet
- Claude 3.5 Haiku
- Claude 3.5 Sonnet
- Claude 3.5 Sonnet v2
- Claude Opus 4
- Claude Sonnet 4.5

### 3. **Cohere**
- Command シリーズ
- Command R
- Command R+
- Embed モデル

### 4. **Meta**
- Llama 2
- Llama 3.1
- Llama 3.2（複数のサイズ）
- Llama 4 vision モデル

### 5. **Amazon Titan**
- Titan Text G1 - Express
- Titan Text G1 - Lite
- Titan Text Embeddings V2
- Titan Embeddings G1 - Text
- Titan Image Generator G1
- Nova Lite
- Nova Micro
- Nova Pro
- Nova 2 Lite
- Nova Canvas

### 6. **Mistral AI**
- Mistral Large 3
- Ministral 3 3B
- Ministral 3 8B
- Ministral 3 14B
- Magistral Small 1.2
- Voxtral Mini 1.0
- Voxtral Small 1.0

### 7. **Stability AI**
- Stable Diffusion（画像生成）
- Stable Diffusion XL

### 8. **Google**
- Gemma 3 4B
- Gemma 3 12B
- Gemma 3 27B

### 9. **NVIDIA**
- NVIDIA Nemotron Nano 2 9B
- NVIDIA Nemotron Nano 2 VL 12B

### 10. **OpenAI**
- gpt-oss-safeguard-20b
- gpt-oss-safeguard-120b

### 11. **DeepSeek**
- DeepSeek-R1

### 12. **MiniMax AI**
- MiniMax M2

### 13. **Moonshot AI**
- Kimi K2 Thinking

### 14. **Qwen**
- Qwen3-Next-80B-A3B
- Qwen3-VL-235B-A22B

### 15. その他のプロバイダー
- **Luma AI**
- **TwelveLabs**
- **Writer AI**

## モデルの種類と機能

Amazon Bedrockのモデルは、以下のような様々なタスクに対応しています：

### テキスト生成・処理
- 質問応答
- 文書要約
- コンテンツ生成
- 翻訳
- コード生成

### マルチモーダル
- 画像とテキストの理解
- 音声認識（Speech-to-text）
- ビデオ理解

### 埋め込み（Embeddings）
- テキスト埋め込み
- RAG（Retrieval Augmented Generation）のためのベクトル化

### 画像生成
- テキストから画像への変換
- 画像編集

## Amazon Bedrock Marketplace

2024年12月に発表された**Amazon Bedrock Marketplace**では、さらに**100以上**のモデルにアクセスできるようになりました。

Marketplaceの主な特徴：
- **100以上の基盤モデル**へのアクセス
- **統一されたカタログ**からのモデル検索
- 特殊なドメイン、言語、タスクに特化したモデル
- ワンクリックでのサブスクリプションとデプロイ
- Bedrock APIs、Agents、Knowledge Bases、Guardrailsとの統合

Marketplaceに参加しているプロバイダー：
- IBM（Granite モデル）
- Zendesk
- Upstages
- Evolutionary Scale
- Arcee AI
- Widn.AI

## 利用方法

Amazon Bedrockのモデルは以下の方法で利用できます：

1. **統一API**による一貫したアクセス
2. **Converse API**によるモデル間の違いを吸収した呼び出し
3. **インタラクティブなプレイグラウンド**（テキスト、チャット、画像）
4. **ファインチューニング**と**継続的事前学習**によるカスタマイズ
5. **モデル評価機能**による最適なモデルの選択
6. **Agents**、**Knowledge Bases**との統合

## リージョンサポート

Amazon Bedrockのモデルは、以下を含む複数のAWSリージョンで利用可能です：

- US East (N. Virginia) - us-east-1
- US East (Ohio) - us-east-2
- US West (Oregon) - us-west-2
- Europe (Frankfurt) - eu-central-1
- Europe (Ireland) - eu-west-1
- Europe (London) - eu-west-2
- Asia Pacific (Tokyo) - ap-northeast-1
- Asia Pacific (Singapore) - ap-southeast-1
- Asia Pacific (Sydney) - ap-southeast-2
- その他多数

※モデルによって利用可能なリージョンが異なります。

## セキュリティとプライバシー

Amazon Bedrockは、以下のエンタープライズグレードのセキュリティ機能を提供：

- データの暗号化
- プロンプトと出力の**非保存・非ログ記録**
- VPC経由での安全なデータ転送
- IAMによるきめ細かなアクセス制御
- **Guardrails**による責任あるAIポリシーの実装
- 自動不正使用検知

## 料金モデル

- **従量課金制**：使用した分だけ支払い
- APIコールベースの課金
- Provisioned Throughputによるスループット確保オプション
- Marketplaceモデルの場合：ソフトウェア料金 + ホスティング料金

## まとめ

Amazon Bedrockは、**15以上の主要AIプロバイダー**から**数百のモデル**にアクセスでき、さらにMarketplace経由で**100以上の追加モデル**を利用できる包括的なプラットフォームです。インフラ管理の手間なく、統一されたAPIで最先端のAIモデルを活用し、セキュアに本番環境へデプロイできます。

## 参考リンク

- [Amazon Bedrock 公式ページ](https://aws.amazon.com/bedrock/)
- [Supported foundation models - Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/models-supported.html)
- [Amazon Bedrock Marketplace](https://aws.amazon.com/bedrock/marketplace/)
- [Amazon Bedrock Model Choice](https://aws.amazon.com/bedrock/model-choice/)
