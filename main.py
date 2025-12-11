"""Streamlit UI for generating Blender-ready animation JSON via Gemini.

The UI intentionally stays minimal: one input, a history sidebar, and a JSON viewer.
"""

from __future__ import annotations

import streamlit as st

import ai_engine
import config
import file_manager


HISTORY_STATE_KEY = "history"
CURRENT_VIEW_STATE_KEY = "current_view"
FONT_AWESOME_STATE_KEY = "_fa6_injected"
FONT_AWESOME_CSS = "https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.0/css/all.min.css"


def _inject_font_awesome() -> None:
    """Inject Font Awesome 6 CSS.

    Streamlit does not ship with Font Awesome. We load it from a public CDN so we
    can replace UI emojis with standard icons.

    If the CDN is blocked/unavailable, the UI continues to work (icons simply
    won't render).
    """

    if st.session_state.get(FONT_AWESOME_STATE_KEY):
        return

    st.markdown(
        f"""
<link rel="stylesheet" href="{FONT_AWESOME_CSS}">
""",
        unsafe_allow_html=True,
    )
    st.session_state[FONT_AWESOME_STATE_KEY] = True


def _fa(icon_name: str) -> str:
    """Return an HTML snippet for a Font Awesome 6 solid icon."""

    return f'<i class="fa-solid fa-{icon_name}" aria-hidden="true"></i>'


st.set_page_config(page_title="Gemini 3D Engine", layout="centered")
_inject_font_awesome()

st.markdown(f"# {_fa('cube')}&nbsp;&nbsp;Gemini 3D Engine", unsafe_allow_html=True)

if HISTORY_STATE_KEY not in st.session_state:
    st.session_state[HISTORY_STATE_KEY] = file_manager.load_history_from_disk()


with st.sidebar:
    st.markdown(f"### {_fa('gear')}&nbsp;&nbsp;Settings", unsafe_allow_html=True)

    if config.API_KEY:
        st.success("API key loaded")
        api_key = config.API_KEY
    else:
        api_key = st.text_input("Gemini API key", type="password")
        st.info("Tip: add GEMINI_API_KEY to .env to auto-load")

    st.divider()
    st.markdown(f"### {_fa('book')}&nbsp;&nbsp;Library", unsafe_allow_html=True)

    history = st.session_state[HISTORY_STATE_KEY]
    if not history:
        st.caption("No animations found")
    else:
        for item in history:
            label = f"{item['prompt'][:28]}"
            if st.button(label, key=item["file_path"]):
                st.session_state[CURRENT_VIEW_STATE_KEY] = item


prompt = st.text_input(
    "Motion command",
    placeholder="e.g., A soldier crouching for cover",
)

if st.button("Generate motion", type="primary"):
    if not api_key:
        st.error("API key is missing")
    elif not prompt:
        st.warning("Enter a prompt")
    else:
        try:
            with st.spinner("Generating motion data..."):
                data = ai_engine.generate_motion_data(api_key, prompt)
                file_manager.save_animation(data, prompt)

            st.session_state[HISTORY_STATE_KEY] = file_manager.load_history_from_disk()
            st.session_state[CURRENT_VIEW_STATE_KEY] = st.session_state[HISTORY_STATE_KEY][0]
            st.rerun()
        except Exception as exc:
            st.error(str(exc))


if CURRENT_VIEW_STATE_KEY in st.session_state:
    item = st.session_state[CURRENT_VIEW_STATE_KEY]

    st.divider()
    st.subheader(item["prompt"])
    st.caption(f"File: `{item['file_path']}`")
    st.info("Ready for Blender")

    with st.expander("View JSON"):
        st.json(item["data"])