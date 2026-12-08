# 📄 AI Technical Paper Summarizer (AI技術論文要約アシスタント)

[English](#english) | [日本語](#japanese)

---

<a name="english"></a>
## 🇬🇧 English

An end-to-end, lightweight web application that extracts text from academic PDF papers and generates structured, multi-language technical summaries (English, Japanese, Simplified Chinese) in real time using the Google Gemini API and Streamlit.

### ✨ Key Engineering Highlights

* **Modular Architecture (Separation of Concerns):** Decoupled PDF text extraction (`core/pdf_parser.py`), LLM inference (`core/summarizer.py`), and frontend UI (`app.py`) for clean maintainability and independent unit testing.
* **Intelligent Reference Truncation:** Automatically detects and strips trailing `References` / `Bibliography` sections using case-insensitive reverse-index matching (`rfind`) to minimize noise and optimize token consumption.
* **Model Fallback & Resilience:** Built-in exception handling (`APIError`) that catches `503 UNAVAILABLE` high-demand spikes and seamlessly falls back to secondary lightweight models without disrupting the user experience.
* **Real-Time Streaming UI:** Leverages `generate_content_stream` paired with `st.write_stream` to deliver low-latency, typewriter-style Markdown and LaTeX formula rendering.
* **Dynamic Multi-Language Control:** Injects strict, dual-anchored language system instructions at runtime to generate native-quality academic summaries in **English**, **Japanese (日本語)**, and **Simplified Chinese (简体中文)** regardless of the source paper's language.

### 🏗️ Project Structure

```text
paper_summarizer/
├── app.py                  # Streamlit web application entry point & UI controls
├── core/
│   ├── __init__.py
│   ├── pdf_parser.py       # PDF text extraction & reference-stripping logic
│   └── summarizer.py       # Gemini API integration, dynamic prompt injection & fallback logic
├── .env                    # API credentials (excluded from version control)
├── .gitignore              # Git ignore rules
├── requirements.txt        # Project dependencies
└── README.md               # Project documentation
```

### 🛠️ Tech Stack

* **Language:** Python 3.11+
* **LLM SDK:** Google GenAI SDK (`google-genai`)
* **PDF Parsing:** `pypdf`
* **Frontend Framework:** `Streamlit`
* **Environment Management:** `python-dotenv`

### 🚀 Quick Start

#### 1. Clone the repository
```bash
git clone https://github.com/your-username/paper_summarizer.git
cd paper_summarizer
```

#### 2. Set up a virtual environment & install dependencies
```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
```

#### 3. Configure environment variables
Create a `.env` file in the root directory and add your Gemini API key:
```env
GEMINI_API_KEY=your_actual_api_key_here
```

#### 4. Run the application
```bash
streamlit run app.py
```

### 🔮 Future Roadmap
* **Multimodal PDF Ingestion:** Pass raw PDF bytes directly to Gemini's multimodal endpoint to preserve complex multi-line equations and figures in math-heavy papers.
* **Session Caching & Export:** Implement `st.session_state` caching and one-click `.md` / `.pdf` summary export.

---

<a name="japanese"></a>
## 🇯🇵 日本語

学術論文（PDF）から本文テキストを抽出し、Google Gemini API と Streamlit を用いて構造化された技術要約（英語・日本語・簡体字中国語の3言語対応）をリアルタイムで生成する Web アプリケーションです。

### ✨ 技術的工夫・設計のポイント

* **責務分離に基づいたモジュール設計：** PDF解析（`core/pdf_parser.py`）、LLM推論・プロンプト制御（`core/summarizer.py`）、UI描画（`app.py`）を明確に分離し、保守性とテスト容易性を高めました。
* **参考文献セクションの自動トリミング：** 大文字・小文字を区別しない後方一致検索（`rfind`）により、論文末尾の `References` 以降を自動的に除外。ノイズ削減とトークン消費量の最適化を実現しています。
* **モデルフォールバックによる可用性確保：** APIの高負荷時（`503 UNAVAILABLE` エラー発生時）に例外を捕捉し、自動的に代替の軽量モデルへ切り替えるフォールバック機構を実装し、安定したレスポンスを確保しています。
* **ストリーミング出力による UX 向上：** `generate_content_stream` と `st.write_stream` を組み合わせることで、初速の待ち時間を短縮し、Markdown 形式および LaTeX 数式をリアルタイムでレンダリングします。
* **動的な多言語プロンプト制御：** 実行時にシステムプロンプトへ言語制約を動的に注入することで、元論文の言語に関わらず **English / 日本語 / 简体中文** の3言語で自然な学術要約を出力します。

### 🛠️ 使用技術（Tech Stack）

* **言語:** Python 3.11+
* **生成AI SDK:** Google GenAI SDK (`google-genai`)
* **PDF解析:** `pypdf`
* **フロントエンド:** `Streamlit`
* **環境変数管理:** `python-dotenv`

### 🚀 セットアップ・起動方法

#### 1. リポジトリのクローン
```bash
git clone https://github.com/your-username/paper_summarizer.git
cd paper_summarizer
```

#### 2. 仮想環境の作成と依存ライブラリのインストール
```bash
python -m venv .venv
# Windows の場合
.venv\Scripts\activate
# macOS / Linux の場合
source .venv/bin/activate

pip install -r requirements.txt
```

#### 3. 環境変数の設定
プロジェクトルートに `.env` ファイルを作成し、Gemini API キーを設定してください：
```env
GEMINI_API_KEY=your_actual_api_key_here
```

#### 4. アプリケーションの起動
```bash
streamlit run app.py
```

### 🔮 今後の展望（Future Work）
* **マルチモーダル入力への対応：** 数式や図表が密集した論文に対し、PDFのバイナリデータを直接 Gemini へ渡すことで視覚的な数式認識精度を向上させる。
* **履歴保持とエクスポート機能：** セッション状態管理（`st.session_state`）の導入および、生成された要約の Markdown ダウンロード機能の追加。