"""各ライティング機能の入力欄と、AIへの依頼文。

それぞれの関数は入力欄を表示し、(題名, システム指示, 依頼文) を返す。
入力が足りないときは None を返す。
"""
import streamlit as st

BASE = (
    "あなたは日本語のプロのライターです。読みやすく自然な日本語で書きます。"
    "前置きや「承知しました」などのあいさつは書かず、すぐに本文を出力します。"
)


def blog():
    theme = st.text_input("テーマ", placeholder="例：在宅ワークで集中力を保つコツ")
    c1, c2 = st.columns(2)
    reader = c1.text_input("読者", placeholder="例：在宅勤務を始めたばかりの会社員")
    tone = c2.selectbox("トーン", ["親しみやすい", "ていねい", "専門的", "カジュアル", "熱量高め"])
    keywords = st.text_input("入れたいキーワード（任意）", placeholder="例：ポモドーロ、休憩、作業環境")
    c3, c4 = st.columns(2)
    length = c3.select_slider("文字数のめやす", [800, 1500, 2000, 3000, 5000], value=2000)
    mode = c4.radio("作るもの", ["記事の全文", "構成案だけ"], horizontal=True)
    memo = st.text_area("伝えたいこと・体験談（任意）", height=100)
    if not theme:
        return None
    if mode == "構成案だけ":
        task = "ブログ記事の構成案（タイトル案3つ、導入の要点、H2/H3の見出しと各見出しで書く内容の要点、まとめ）を作ってください。"
    else:
        task = (
            f"ブログ記事を約{length}字で書いてください。"
            "タイトル、導入、H2/H3の見出しを使った本文、まとめの順にMarkdownで書きます。"
        )
    prompt = f"""{task}
- テーマ：{theme}
- 読者：{reader or "一般の読者"}
- トーン：{tone}
- キーワード：{keywords or "指定なし"}
- 伝えたいこと・体験談：{memo or "特になし"}"""
    return theme, BASE + "SEOを意識しつつ、読者の悩みに寄り添う記事を書きます。", prompt


def email():
    received = st.text_area("届いたメール", height=180, placeholder="返信したいメールをここに貼り付け")
    intent = st.text_area("返信で伝えたいこと", height=80, placeholder="例：日程はOK。ただし開始を30分遅らせたい")
    c1, c2, c3 = st.columns(3)
    politeness = c1.selectbox("ていねいさ", ["ふつう（社外向け）", "とてもていねい", "社内向け", "親しい人向け"])
    length = c2.selectbox("長さ", ["ふつう", "短め", "しっかり"])
    name = c3.text_input("自分の名前（任意）")
    count = st.radio("案の数", [1, 2, 3], horizontal=True)
    if not received:
        return None
    prompt = f"""次のメールへの返信を{count}案書いてください。案ごとに「件名」と「本文」を出してください。
- 返信で伝えたいこと：{intent or "メールの内容に合わせて適切に"}
- ていねいさ：{politeness}
- 長さ：{length}
- 署名の名前：{name or "（名前）"}

---届いたメール---
{received}"""
    return received.strip().splitlines()[0], BASE + "ビジネスメールに詳しく、相手に失礼のない返信を書きます。", prompt


def summary():
    text = st.text_area("要約したい文章", height=250)
    c1, c2 = st.columns(2)
    form = c1.selectbox("形式", ["3行で", "箇条書き", "一文で", "見出しつきで詳しめ", "要点と次にやること"])
    target = c2.selectbox("だれ向け", ["自分用", "上司への報告", "子どもにもわかるように"])
    if not text:
        return None
    prompt = f"""次の文章を要約してください。
- 形式：{form}
- だれ向け：{target}
- 元の文章にない情報は足さないでください。

---文章---
{text}"""
    return text.strip()[:30], BASE + "要点を正確につかむのが得意です。", prompt, 0.3


def proofread():
    text = st.text_area("直したい文章", height=250)
    level = st.radio("直し方", ["誤字・脱字だけ", "読みやすく整える", "しっかり書き直す"], horizontal=True)
    explain = st.checkbox("直したところの説明もつける", value=True)
    if not text:
        return None
    extra = "最後に「直したところ」を箇条書きで説明してください。" if explain else ""
    prompt = f"""次の文章を校正してください。直し方：{level}。
まず直した文章を出し、{extra}

---文章---
{text}"""
    return text.strip()[:30], BASE + "校正・編集のプロです。意味は変えずに直します。", prompt, 0.3


def rephrase():
    text = st.text_area("言い換えたい文章", height=200)
    tone = st.selectbox(
        "どんな感じに",
        ["ていねいに", "やわらかく", "カジュアルに", "ビジネス向けに", "短く簡潔に", "わかりやすく", "前向きに", "ユーモアを入れて"],
    )
    count = st.radio("案の数", [1, 2, 3], index=2, horizontal=True)
    if not text:
        return None
    prompt = f"""次の文章を「{tone}」言い換えた案を{count}つ出してください。意味は変えないでください。

---文章---
{text}"""
    return text.strip()[:30], BASE, prompt


def translate():
    text = st.text_area("翻訳したい文章", height=200)
    c1, c2 = st.columns(2)
    lang = c1.selectbox("翻訳先", ["英語", "日本語", "中国語（簡体字）", "韓国語", "スペイン語", "フランス語"])
    style = c2.selectbox("訳し方", ["自然な訳", "ビジネス向け", "カジュアル", "直訳に近く"])
    if not text:
        return None
    prompt = f"""次の文章を{lang}に翻訳してください。訳し方：{style}。
訳文のあとに、ニュアンスの注意点があれば日本語で短く補足してください。

---文章---
{text}"""
    return text.strip()[:30], BASE + "翻訳家として、文化の違いも考えて訳します。", prompt, 0.3


def sns():
    topic = st.text_area("投稿したい内容", height=120, placeholder="例：新しいブログ記事を公開した。在宅ワークのコツ")
    c1, c2, c3 = st.columns(3)
    platform = c1.selectbox("SNS", ["X（旧Twitter）", "Instagram", "Threads", "LinkedIn", "Facebook"])
    count = c2.selectbox("案の数", [3, 1, 5])
    tags = c3.checkbox("ハッシュタグをつける", value=True)
    emoji = st.checkbox("絵文字を使う", value=True)
    if not topic:
        return None
    prompt = f"""次の内容で{platform}の投稿文を{count}案作ってください。
- {platform}の文字数や文化に合わせる
- ハッシュタグ：{"つける" if tags else "つけない"}
- 絵文字：{"使う" if emoji else "使わない"}

---内容---
{topic}"""
    return topic.strip()[:30], BASE + "SNSマーケティングに詳しく、反応が集まる文章を書きます。", prompt, 0.9


def titles():
    topic = st.text_area("内容・商品・記事の説明", height=120)
    c1, c2 = st.columns(2)
    kind = c1.selectbox("作るもの", ["ブログのタイトル", "キャッチコピー", "メールの件名", "YouTubeのタイトル", "商品名"])
    count = c2.selectbox("案の数", [10, 5, 20])
    if not topic:
        return None
    prompt = f"""次の内容に合う「{kind}」を{count}案、番号つきで出してください。
方向性（わかりやすい・興味をひく・数字を使う など）をばらけさせ、案ごとに一言でねらいを添えてください。

---内容---
{topic}"""
    return topic.strip()[:30], BASE + "コピーライターです。", prompt, 1.0


TOOLS = {
    "blog": ("𓏞", "ブログ記事", "テーマから記事や構成案を書きます", blog),
    "email": ("𓅃", "メール返信", "届いたメールへの返信を考えます", email),
    "summary": ("𓂀", "要約", "長い文章を短くまとめます", summary),
    "proofread": ("𓆣", "校正・推敲", "誤字を直し、読みやすく整えます", proofread),
    "rephrase": ("𓇳", "言い換え", "文章の雰囲気を変えます", rephrase),
    "translate": ("𓊝", "翻訳", "ほかの言葉に訳します", translate),
    "sns": ("𓅓", "SNS投稿", "SNSに合わせた投稿文を作ります", sns),
    "titles": ("𓋹", "タイトル・コピー案", "タイトルや見出しの案をたくさん出します", titles),
}
