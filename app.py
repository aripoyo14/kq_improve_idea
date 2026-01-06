"""
研究パートナー探索エージェント - Streamlitアプリケーション
"""

import streamlit as st
from agent_engine import ChallengeExtractor
import os
from dotenv import load_dotenv

# .envファイルから環境変数を読み込む
load_dotenv()


# ==================== ページ設定 ====================
st.set_page_config(
    page_title="研究パートナー探索エージェント",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================== セッション状態の初期化 ====================
if "challenge_result" not in st.session_state:
    st.session_state.challenge_result = None


# ==================== サイドバー: 入力フォーム ====================
st.sidebar.title("🔬 技術課題抽出エージェント")
st.sidebar.markdown("---")

st.sidebar.markdown("### 📝 開発案件情報を入力")

# APIキーの設定（.envからGEMINI_API_KEYを読み取る）
api_key = os.getenv("GEMINI_API_KEY", "")

# APIキーを環境変数に設定（LangChainがGOOGLE_API_KEYを探すため）
if api_key:
    os.environ["GOOGLE_API_KEY"] = api_key

# 入力フォーム
project_name = st.sidebar.text_input(
    "開発案件名 *",
    placeholder="例: 次世代デウテリウム創薬における「H/D同位体異性体」の超精密分取システムの開発",
    help="開発案件の名称を入力してください"
)

project_content = st.sidebar.text_area(
    "案件内容 *",
    height=200,
    placeholder="""【背景と課題】
医薬品の代謝安定性を向上させるデウテリウム創薬において、合成過程で生じる「H/D同位体異性体」の分離が困難。

【提案内容】
「C60/C70フラーレン固定相によるCH–π/CD–π相互作用の差」をコア技術とし、同位体差を識別する専用カラムおよび分取プロセスを開発する。

【期待効果】
高純度なデウテリウム標識化合物の製造を実現し、創薬開発の加速に貢献。""",
    help="案件の背景、提案内容、期待効果などを詳しく記述してください"
)

industry = st.sidebar.selectbox(
    "業種 / 事業内容 *",
    ["医薬品", "化学", "材料", "食品", "環境", "エネルギー", "IT・ソフトウェア", "その他"],
    help="該当する業種を選択してください"
)

# 実行ボタン
st.sidebar.markdown("---")
execute_button = st.sidebar.button(
    "🚀 分析を実行",
    type="primary",
    use_container_width=True
)

# リセットボタン
if st.sidebar.button("🔄 リセット", use_container_width=True):
    st.session_state.challenge_result = None
    st.rerun()

st.sidebar.markdown("---")
st.sidebar.markdown("### ℹ️ 使い方")
st.sidebar.markdown("""
1. 開発案件情報を入力
2. 「分析を実行」をクリック
3. 結果を確認

**注意**: `.env`ファイルに`GEMINI_API_KEY`を設定してください。
""")



# ==================== メインエリア ====================
st.title("🔬 技術課題抽出エージェント")
st.markdown("開発案件情報から技術課題を抽出します")

# APIキーのチェック
if not api_key:
    st.warning("⚠️ .envファイルにGEMINI_API_KEYを設定してください。")
    st.stop()

# 入力チェック
if not project_name or not project_content:
    st.info("👈 サイドバーで開発案件情報を入力してください。")
    st.stop()

# 実行処理
if execute_button:
    error_occurred = False
    error_message = None
    
    try:
        with st.spinner("分析を実行中..."):
            # 技術課題の抽出
            st.info("📊 案件情報から技術課題を抽出中...")
            extractor = ChallengeExtractor()
            challenge_result = extractor.extract(project_name, project_content, industry)
            st.session_state.challenge_result = challenge_result
            st.success("✅ 分析が完了しました！")
            st.rerun()
            
    except Exception as e:
        error_message = f"❌ エラーが発生しました: {str(e)}"
        st.error(error_message)
        st.stop()


# ==================== 結果表示 ====================

if st.session_state.challenge_result:
    st.markdown("---")
    st.header("📊 抽出された技術課題とキーワード")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🔑 選定された技術課題")
        st.markdown(f"**{st.session_state.challenge_result.challenge}**")
    
    with col2:
        st.subheader("🏷️ 検索用キーワード")
        keywords_str = ", ".join([f"`{kw}`" for kw in st.session_state.challenge_result.keywords])
        st.markdown(keywords_str)
    
    # 思考過程の表示
    if hasattr(st.session_state.challenge_result, 'reasoning') and st.session_state.challenge_result.reasoning:
        st.markdown("---")
        st.subheader("💭 技術課題を選定した理由と思考プロセス")
        st.markdown(st.session_state.challenge_result.reasoning)

# フッター
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: gray;'>"
    "技術課題抽出エージェント MVP | Powered by Streamlit & LangChain"
    "</div>",
    unsafe_allow_html=True
)

