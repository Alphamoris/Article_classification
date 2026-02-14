import streamlit as st

from config import CATEGORY_ICONS, MODEL_REGISTRY


def render_header():
    st.markdown(
        """
        <div style="text-align: center; padding: 1rem 0 0.5rem 0;">
            <h1 style="
                font-size: 2.75rem;
                font-weight: 800;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 50%, #f093fb 100%);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
                margin-bottom: 0.25rem;
                letter-spacing: -1px;
            ">📰 NewsLens AI</h1>
            <p style="color: #718096; font-size: 1.05rem; font-weight: 400;">
                Classify articles instantly with ML, Deep Learning & Transformer models
            </p>
        </div>
        <div class="divider"></div>
        """,
        unsafe_allow_html=True,
    )


def render_sidebar_user_info(username):
    st.markdown(
        f"""
        <div class="user-greeting">
            <p style="margin: 0; color: #a0aec0; font-size: 0.8rem; text-transform: uppercase; letter-spacing: 1px; font-weight: 600;">
                Logged in as
            </p>
            <p style="margin: 0.25rem 0 0 0; color: #e2e8f0; font-size: 1.15rem; font-weight: 700;">
                👤 {username}
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_model_badge(model_name):
    model_type = MODEL_REGISTRY[model_name]["type"]
    badge_classes = {"ml": "badge-ml", "dl": "badge-dl", "transformer": "badge-transformer"}
    type_labels = {"ml": "Machine Learning", "dl": "Deep Learning", "transformer": "Transformer"}
    type_icons = {"ml": "🔢", "dl": "🧠", "transformer": "🤖"}
    badge_class = badge_classes.get(model_type, "badge-ml")
    label = type_labels.get(model_type, "Unknown")
    icon = type_icons.get(model_type, "📦")
    st.markdown(
        f'<span class="model-badge {badge_class}">{icon} {label}</span>',
        unsafe_allow_html=True,
    )


def render_model_info(model_name):
    info = MODEL_REGISTRY.get(model_name, {})
    description = info.get("description", "")
    st.markdown(
        f"""
        <div class="glass-card" style="padding: 1rem 1.25rem;">
            <p style="margin: 0; color: #a0aec0; font-size: 0.9rem; line-height: 1.6;">
                {description}
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_result_card(category, confidence):
    icon = CATEGORY_ICONS.get(category, "📄")
    if confidence >= 80:
        conf_class = "confidence-high"
    elif confidence >= 50:
        conf_class = "confidence-mid"
    else:
        conf_class = "confidence-low"

    st.markdown(
        f"""
        <div class="result-card">
            <p style="text-align: center; color: #718096; font-size: 0.85rem; text-transform: uppercase;
                      letter-spacing: 1.5px; font-weight: 600; margin-bottom: 0.5rem;">
                Predicted Category
            </p>
            <div class="result-category">{icon} {category}</div>
            <div class="confidence-value {conf_class}">{confidence:.1f}%</div>
            <p class="result-confidence">Confidence Score</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_score_bars(all_scores):
    st.markdown(
        """
        <p style="color: #a0aec0; font-size: 0.85rem; text-transform: uppercase;
                  letter-spacing: 1px; font-weight: 600; margin-bottom: 0.75rem;">
            Class Probabilities
        </p>
        """,
        unsafe_allow_html=True,
    )
    sorted_scores = sorted(all_scores.items(), key=lambda x: x[1], reverse=True)
    for label, score in sorted_scores:
        icon = CATEGORY_ICONS.get(label, "📄")
        st.markdown(
            f"""
            <div class="score-bar-container">
                <div class="score-bar-label">
                    <span>{icon} {label}</span>
                    <span style="color: #667eea; font-weight: 700;">{score:.1f}%</span>
                </div>
                <div class="score-bar-track">
                    <div class="score-bar-fill" style="width: {score}%;"></div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )


def render_empty_state():
    st.markdown(
        """
        <div style="text-align: center; padding: 4rem 2rem;">
            <p style="font-size: 4rem; margin-bottom: 1rem;">📝</p>
            <h3 style="color: #a0aec0; font-weight: 600; margin-bottom: 0.5rem;">
                Paste an Article to Get Started
            </h3>
            <p style="color: #718096; font-size: 0.95rem; max-width: 400px; margin: 0 auto; line-height: 1.6;">
                Enter a news article in the text area, select your preferred model,
                and click <strong style="color: #667eea;">Classify</strong> to see the prediction.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
