# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## このアプリ
「かこーっ」（仮の名前）：個人用のAIライティングツール。Python + Streamlit + Gemini API で作る。データベースとログインはない。デザインは「古代エジプト風×可愛いファラオ」。

ユーザーはプログラミング初心者。日本語で、専門用語をできるだけ使わずに話し、結論を先に言う。決めてもらうことは、選択肢と「おすすめ」を付けて1〜3問ずつ聞く。
ほかのアプリの共通ルールは `~/Desktop/claude code 入門/CLAUDE.md` にある。このフォルダでは自動で読み込まれないので、要点をここに書いておく。
- **完全無料**：有料プランや、クレジットカードの登録が必要なものは使わない。Gemini の無料枠の上限は、公式ページで確かめてから説明する。
- **公開とGitHubへの保存**は、毎回ユーザーに確認してから行う。
- アプリの台帳は `~/Desktop/claude code 入門/README.md` にある（このアプリはまだ載っていない）。

## コマンド
```bash
python3 -m venv .venv
.venv/bin/pip install --only-binary=:all: -r requirements.txt   # Mac の Python 3.9 では、--only-binary を付けないと cryptography のビルドで失敗する
.venv/bin/streamlit run app.py        # http://localhost:8502（.streamlit/config.toml で、このMacの中だけで開く設定）
.venv/bin/python tests/test_app.py    # 自動テスト（APIキーなしのお試しモードで、全ページを順に確かめる）
```
テストは1つのスクリプトで、各ページを順に開く。1ページだけ確かめるときは、`main()` のページの一覧をしぼる。

## しくみ
- `app.py`：画面全体。CSS を埋め込んだテーマ、ファラオの絵（SVG）、サイドバーでのページ切り替え、履歴ページを担当する。各機能ページの描画は、すべて `tools.TOOLS` から作る。
- `tools.py`：機能ごとに、関数を1つと `TOOLS` の登録1行がある。関数は Streamlit の入力欄を描き、`(題名, システム指示, 依頼文[, temperature])` を返す。必須の入力が空なら `None` を返し、ボタンが押せなくなる。**新しい機能を足すときは、関数を書いて `TOOLS` に登録するだけでよい。**
- `ai.py`：Gemini（`google-genai` SDK）へ、文章を少しずつ受け取る形でリクエストを送る。`.env` に `GEMINI_API_KEY` がないときは「お試しモード」になり、依頼文をそのまま流す見本を返す。キーなしでも画面を確かめられるのはこのため。モデルは `.env` の `GEMINI_MODEL` で変えられる（初期値は `gemini-3.8-flash`）。書き始める前に 503・429 で失敗したら、`FALLBACKS`（3.6-flash → 3.5-flash-lite）の順に自動で試す。2026-11 時点で 3.8-flash は混雑で 503 になりやすい。
- `history.py`：作った文章を `history.json` に保存する（最大200件、新しい順）。テストでは `history.PATH` を差し替えて、本物の履歴に触らない。
- 生成した結果は `st.session_state["results"][ページ]` に保存し、`st.rerun()` で保存済みの表示（コピー用・ファイル保存）に切り替える。

## Git に入れないもの
`.env`（APIキー）、`history.json`（個人の文章）、`.venv/` は `.gitignore` で対象外にしてある。
