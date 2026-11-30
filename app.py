"""かこーっ：かわいいファラオのAIライティングツール"""
import streamlit as st

import ai
import history
from tools import TOOLS

st.set_page_config(page_title="かこーっ", page_icon="𓋹", layout="wide")

PHARAOH = """
<svg viewBox="0 0 120 120" width="{w}" height="{w}" aria-hidden="true">
  <path d="M60 8 C30 8 18 28 16 52 L8 100 L36 92 L40 60 L80 60 L84 92 L112 100 L104 52 C102 28 90 8 60 8Z" fill="#1f4fa3"/>
  <g stroke="#f2c14e" stroke-width="5" fill="none">
    <path d="M22 40 L12 98"/><path d="M98 40 L108 98"/>
    <path d="M26 30 Q60 10 94 30"/>
  </g>
  <path d="M30 34 Q60 22 90 34 L90 46 L30 46Z" fill="#f2c14e"/>
  <circle cx="60" cy="66" r="28" fill="#f3c9a0"/>
  <path d="M60 30 l-6 10 h12z" fill="#e0533d"/>
  <ellipse cx="49" cy="64" rx="4" ry="5" fill="#2b1d12"/>
  <ellipse cx="71" cy="64" rx="4" ry="5" fill="#2b1d12"/>
  <path d="M41 62 q8 -6 14 0 M65 62 q6 -6 14 0" stroke="#2b1d12" stroke-width="2.5" fill="none"/>
  <path d="M53 68 l-6 4 M67 68 l6 4" stroke="#2b1d12" stroke-width="2" />
  <circle cx="44" cy="74" r="4" fill="#f59b8b" opacity=".7"/>
  <circle cx="76" cy="74" r="4" fill="#f59b8b" opacity=".7"/>
  <path d="M53 78 q7 6 14 0" stroke="#2b1d12" stroke-width="2.5" fill="none" stroke-linecap="round"/>
  <path d="M55 93 h10 l-2 18 h-6z" fill="#f2c14e" stroke="#c8952a" stroke-width="1.5"/>
</svg>
"""

st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Zen+Maru+Gothic:wght@400;700;900&family=Noto+Sans+Egyptian+Hieroglyphs&display=swap');
:root{
  --sand:#f7eed8; --sand2:#efe0bd; --gold:#d9a72b; --gold-d:#a87a12;
  --lapis:#1f4fa3; --lapis-d:#163a7a; --ink:#3a2a18; --terra:#c8553d;
}
html, body, [class*="css"], .stMarkdown, button, input, textarea, select, label {
  font-family:'Zen Maru Gothic','Noto Sans Egyptian Hieroglyphs',sans-serif !important;
}
.stApp{
  background:
    repeating-linear-gradient(90deg, transparent 0 46px, rgba(217,167,43,.06) 46px 48px),
    var(--sand);
}
[data-testid="stSidebar"]{
  background:linear-gradient(180deg,var(--lapis-d),var(--lapis));
  border-right:6px solid var(--gold);
}
[data-testid="stSidebar"] *{ color:#fdf6e3 !important; }
[data-testid="stSidebar"] [role="radiogroup"] label{
  padding:.45rem .6rem; border-radius:12px; margin-bottom:2px; transition:background .15s;
}
[data-testid="stSidebar"] [role="radiogroup"] label:hover{ background:rgba(255,255,255,.1); }
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked){
  background:var(--gold); }
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) *{ color:var(--lapis-d) !important; font-weight:700; }
.brand{ text-align:center; margin:-1rem 0 1rem; }
.brand h1{ font-size:2rem; font-weight:900; margin:.2rem 0 0; letter-spacing:.08em;
  color:var(--gold) !important; text-shadow:0 2px 0 var(--lapis-d); }
.brand p{ font-size:.8rem; opacity:.85; margin:0; }
.frieze{ color:var(--gold-d); letter-spacing:.6em; text-align:center; font-size:1.1rem; opacity:.7;
  font-family:'Noto Sans Egyptian Hieroglyphs',sans-serif !important; overflow:hidden; white-space:nowrap; }
.hero{
  display:flex; gap:1rem; align-items:center;
  background:#fffaf0; border:3px solid var(--gold); border-radius:20px;
  padding:1rem 1.4rem; box-shadow:0 6px 0 var(--sand2); margin:.4rem 0 1.2rem;
}
.hero .glyph{ font-size:2.6rem; color:var(--lapis); line-height:1;
  font-family:'Noto Sans Egyptian Hieroglyphs',sans-serif !important; }
.hero h2{ margin:0; color:var(--lapis-d); font-weight:900; font-size:1.6rem; padding:0; }
.hero p{ margin:.1rem 0 0; color:var(--ink); opacity:.8; }
.demo{ background:#fff3d6; border:2px dashed var(--gold); border-radius:14px; padding:.6rem 1rem;
  color:var(--ink); font-size:.9rem; margin-bottom:1rem; }
.stTextInput input, .stTextArea textarea, [data-baseweb="select"] > div{
  background:#fffdf7 !important; border-radius:12px !important;
}
.stButton > button[kind="primary"], .stDownloadButton > button{
  border-radius:999px; font-weight:700; padding:.55rem 1.6rem;
  border:none; box-shadow:0 4px 0 var(--gold-d);
}
.stButton > button[kind="primary"]{ background:var(--gold); color:var(--lapis-d); font-size:1.05rem; }
.stButton > button[kind="primary"]:hover{ background:#e8b83a; color:var(--lapis-d); }
.stButton > button[kind="primary"]:active{ transform:translateY(3px); box-shadow:0 1px 0 var(--gold-d); }
[data-testid="stVerticalBlockBorderWrapper"]{ background:#fffdf7; border-radius:18px; }
.out-title{ color:var(--terra); font-weight:900; margin:.6rem 0 .2rem; }
</style>
""",
    unsafe_allow_html=True,
)

HISTORY = "history"
pages = list(TOOLS.keys()) + [HISTORY]


def label(key):
    if key == HISTORY:
        return "𓉐  履歴"
    icon, name, _, _ = TOOLS[key]
    return f"{icon}  {name}"


with st.sidebar:
    st.markdown(
        f'<div class="brand">{PHARAOH.format(w=96)}<h1>かこーっ</h1>'
        "<p>ファラオがいっしょに書いてくれる</p></div>",
        unsafe_allow_html=True,
    )
    page = st.radio("機能", pages, format_func=label, label_visibility="collapsed")
    st.markdown("---")
    if ai.is_demo():
        st.caption("𓋹 お試しモード（APIキー未設定）")
    else:
        st.caption(f"𓋹 AIモデル：{ai.MODEL}")
    st.caption("無料版では、入力した文章がGoogleのAIの改善に使われることがあります。他人に見せられない内容は入れないでください。")

st.markdown('<div class="frieze">𓋹𓂀𓆣𓇳𓅃𓊝𓏞𓋹𓂀𓆣𓇳𓅃𓊝𓏞𓋹𓂀𓆣𓇳𓅃𓊝𓏞𓋹𓂀𓆣𓇳</div>', unsafe_allow_html=True)


def hero(glyph, title, desc):
    st.markdown(
        f'<div class="hero"><div class="glyph">{glyph}</div>'
        f"<div><h2>{title}</h2><p>{desc}</p></div></div>",
        unsafe_allow_html=True,
    )


def show_output(text, key, name):
    with st.container(border=True):
        st.markdown(text)
    used = st.session_state.get("used_model", {}).get(key)
    if used:
        note = "" if used == ai.MODEL else "（メインのAIが混んでいたので、こちらで書きました）"
        st.caption(f"書いたAI：{used}{note}")
    c1, c2 = st.columns([1, 1])
    with c1.expander("コピー用（右上のボタンでコピー）"):
        st.code(text, language=None)
    c2.download_button(
        "ファイルに保存（.md）", text, file_name=f"{name}.md", mime="text/markdown", key=f"dl-{key}"
    )


# ---------- 履歴 ----------
if page == HISTORY:
    hero("𓉐", "履歴", "これまでに作った文章です（このMacの中だけに保存されています）")
    items = history.load()
    if not items:
        st.info("まだ履歴はありません。文章を作るとここに残ります。")
    names = {k: v[1] for k, v in TOOLS.items()}
    for it in items:
        with st.expander(f"{it['at']}　{names.get(it['tool'], it['tool'])}　｜　{it['title']}"):
            st.markdown(it["output"])
            c1, c2 = st.columns([4, 1])
            with c1.popover("コピー用"):
                st.code(it["output"], language=None)
            if c2.button("消す", key=f"del-{it['id']}"):
                history.delete(it["id"])
                st.rerun()
    if items:
        st.markdown("")
        if st.button("履歴をすべて消す"):
            history.clear()
            st.rerun()
    st.stop()

# ---------- 各機能 ----------
icon, name, desc, render = TOOLS[page]
hero(icon, name, desc)
if ai.is_demo():
    st.markdown(
        '<div class="demo">𓋹 いまは<b>お試しモード</b>です。AIの代わりに見本を表示します。'
        "Gemini API のキーを <code>.env</code> に書くと本物の文章が出ます。</div>",
        unsafe_allow_html=True,
    )

left, right = st.columns([1, 1], gap="large")

with left:
    spec = render()
    go = st.button("𓋹 ファラオに書いてもらう", type="primary", disabled=spec is None, use_container_width=True)
    if spec is None:
        st.caption("必要なところを入力すると、ボタンが押せるようになります。")

results = st.session_state.setdefault("results", {})

with right:
    st.markdown('<div class="out-title">𓏞 できあがり</div>', unsafe_allow_html=True)
    if go and spec:
        title, system, prompt = spec[:3]
        temperature = spec[3] if len(spec) > 3 else 0.7
        try:
            with st.container(border=True):
                text = st.write_stream(ai.stream_text(system, prompt, temperature))
            results[page] = text
            st.session_state.setdefault("used_model", {})[page] = None if ai.is_demo() else ai.last_model
            history.add(page, title, text)
            st.rerun()
        except Exception as e:  # noqa: BLE001
            msg = str(e)
            if "429" in msg or "RESOURCE_EXHAUSTED" in msg:
                st.error("無料で使える回数の上限に達しました。少し時間をおくか、明日（日本時間の夕方に回数が戻ります）にもう一度ためしてください。")
            elif "API key" in msg or "API_KEY" in msg or "403" in msg:
                st.error("APIキーが正しくないようです。.env に書いたキーを確かめてください。")
            elif "404" in msg or "NOT_FOUND" in msg:
                st.error(f"AIモデル「{ai.MODEL}」が見つかりません。.env の GEMINI_MODEL を確かめてください。")
            else:
                st.error("うまく書けませんでした。少し待ってからもう一度ためしてください。")
            with st.expander("くわしい内容"):
                st.code(msg, language=None)
    elif page in results:
        show_output(results[page], page, name)
    else:
        st.markdown(
            f'<div style="text-align:center;opacity:.55;padding:2.5rem 0">{PHARAOH.format(w=110)}'
            "<p>左に入力してボタンを押すと<br>ここに文章が出てきます</p></div>",
            unsafe_allow_html=True,
        )
