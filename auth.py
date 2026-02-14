import streamlit as st

from database import authenticate_user, create_user, log_login


def _init_auth_state():
    defaults = {
        "authenticated": False,
        "user_id": None,
        "username": None,
        "auth_mode": "login",
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def _handle_login(username, password):
    if not username or not password:
        return False, "Please fill in all fields."
    success, user_id = authenticate_user(username, password)
    if success:
        st.session_state.authenticated = True
        st.session_state.user_id = user_id
        st.session_state.username = username
        log_login(user_id)
        return True, "Login successful!"
    return False, "Invalid username or password."


def _handle_signup(username, password, confirm_password):
    if not username or not password or not confirm_password:
        return False, "Please fill in all fields."
    if len(username) < 3:
        return False, "Username must be at least 3 characters."
    if len(password) < 6:
        return False, "Password must be at least 6 characters."
    if password != confirm_password:
        return False, "Passwords do not match."
    return create_user(username, password)


def show_login_page():
    _init_auth_state()

    st.markdown(
        """
        <div style="text-align: center; padding: 2rem 0 1rem 0;">
            <h1 style="
                font-size: 2.5rem;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
                margin-bottom: 0.25rem;
            ">📰 NewsLens AI</h1>
            <p style="color: #8b95a5; font-size: 1.1rem;">
                Intelligent Article Classification Platform
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    col1, col2, col3 = st.columns([1, 1.5, 1])
    with col2:
        tab_login, tab_signup = st.tabs(["🔐 Login", "📝 Sign Up"])

        with tab_login:
            with st.form("login_form", clear_on_submit=False):
                login_user = st.text_input("Username", placeholder="Enter your username", key="login_username")
                login_pass = st.text_input("Password", type="password", placeholder="Enter your password", key="login_password")
                submitted = st.form_submit_button("Sign In", use_container_width=True, type="primary")
                if submitted:
                    success, msg = _handle_login(login_user, login_pass)
                    if success:
                        st.success(msg)
                        st.rerun()
                    else:
                        st.error(msg)

        with tab_signup:
            with st.form("signup_form", clear_on_submit=True):
                signup_user = st.text_input("Username", placeholder="Choose a username", key="signup_username")
                signup_pass = st.text_input("Password", type="password", placeholder="Create a password", key="signup_password")
                signup_confirm = st.text_input("Confirm Password", type="password", placeholder="Re-enter password", key="signup_confirm")
                submitted = st.form_submit_button("Create Account", use_container_width=True, type="primary")
                if submitted:
                    success, msg = _handle_signup(signup_user, signup_pass, signup_confirm)
                    if success:
                        st.success(msg + " Please switch to the Login tab.")
                    else:
                        st.error(msg)


def logout():
    for key in ["authenticated", "user_id", "username"]:
        st.session_state[key] = None
    st.session_state.authenticated = False
    st.rerun()


def is_authenticated():
    _init_auth_state()
    return st.session_state.get("authenticated", False)
