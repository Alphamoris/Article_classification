import streamlit as st

from auth import is_authenticated, logout, show_login_page
from config import MODEL_REGISTRY
from database import init_db, log_login
from predictor import predict
from styles import inject_css
from ui_components import (
    render_empty_state,
    render_header,
    render_model_badge,
    render_model_info,
    render_result_card,
    render_score_bars,
    render_sidebar_user_info,
)

st.set_page_config(
    page_title="NewsLens AI — Article Classifier",
    page_icon="📰",
    layout="wide",
    initial_sidebar_state="expanded",
)

inject_css()
init_db()

if not is_authenticated():
    show_login_page()
    st.stop()

with st.sidebar:
    st.markdown(
        """
        <div style="text-align: center; padding: 0.5rem 0 1rem 0;">
            <h2 style="
                font-size: 1.5rem;
                font-weight: 800;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
                margin-bottom: 0;
            ">📰 NewsLens AI</h2>
        </div>
        """,
        unsafe_allow_html=True,
    )

    render_sidebar_user_info(st.session_state.username)

    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

    st.markdown(
        '<p style="color: #a0aec0; font-size: 0.8rem; text-transform: uppercase; letter-spacing: 1px; font-weight: 600; margin-bottom: 0.5rem;">Select Model</p>',
        unsafe_allow_html=True,
    )

    model_names = list(MODEL_REGISTRY.keys())
    selected_model = st.selectbox(
        "Model",
        model_names,
        index=0,
        label_visibility="collapsed",
    )

    render_model_badge(selected_model)
    render_model_info(selected_model)

    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

    if st.button("🚪 Sign Out", use_container_width=True):
        logout()

render_header()

col_input, col_result = st.columns([1.1, 0.9], gap="large")

with col_input:
    st.markdown(
        """
        <div class="animate-in">
            <p style="color: #a0aec0; font-size: 0.8rem; text-transform: uppercase;
                      letter-spacing: 1px; font-weight: 600; margin-bottom: 0.5rem;">
                Article Content
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    article_text = st.text_area(
        "Paste article",
        height=320,
        placeholder="Paste a news article here...\n\nExample: 'Apple announced record quarterly revenue of $124 billion, driven by strong iPhone sales and growing services revenue across all geographic segments.'",
        label_visibility="collapsed",
    )

    col_btn, col_info = st.columns([1, 2])
    with col_btn:
        classify_clicked = st.button(
            "🔍 Classify",
            type="primary",
            use_container_width=True,
        )
    with col_info:
        if article_text:
            word_count = len(article_text.split())
            st.markdown(
                f'<span class="metric-pill">📝 {word_count} words</span>',
                unsafe_allow_html=True,
            )

with col_result:
    if classify_clicked and article_text.strip():
        log_login(st.session_state.user_id, selected_model)
        with st.spinner(""):
            st.markdown(
                """
                <div style="text-align: center; padding: 2rem;">
                    <p style="color: #667eea; font-size: 1.1rem; font-weight: 600; animation: pulse 1.5s infinite;">
                        ⚡ Analyzing with """ + selected_model + """...
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )
            try:
                result = predict(article_text, selected_model)
                st.empty()
                render_result_card(result["category"], result["confidence"])
                render_score_bars(result["all_scores"])
            except FileNotFoundError:
                st.error(
                    f"Model files not found. Please place the model files in the `models/` directory or configure S3."
                )
            except Exception as e:
                st.error(f"Prediction failed: {str(e)}")

    elif classify_clicked and not article_text.strip():
        st.warning("Please enter some article text to classify.")
    else:
        render_empty_state()
