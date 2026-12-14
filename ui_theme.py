"""Frontend styling module for the TOGO (#D90000 / #FFEA93 / #8DB355) theme."""

from __future__ import annotations

import streamlit as st

SAGE_CREAM_CSS = """
<style>
:root {
    --brand-red: #D90000;
    --brand-red-dark: #B00000;
    --brand-red-tint: rgba(217, 0, 0, 0.12);
    --brand-red-glow: rgba(217, 0, 0, 0.28);
    --brand-yellow: #FFEA93;
    --brand-yellow-soft: #FFF5C4;
    --brand-yellow-deep: #F5DA6E;
    --brand-green: #8DB355;
    --brand-green-dark: #74983E;
    --brand-green-tint: rgba(141, 179, 85, 0.16);
    --brand-green-border: rgba(141, 179, 85, 0.52);
    --app-bg: #FFFDF5;
    --card-bg: #FFFFFF;
    --code-bg: #F4F1E1;
    --ink-text: #1F2418;
    --ink-muted: rgba(31, 36, 24, 0.72);
    --subtle-border: rgba(31, 36, 24, 0.12);
    --subtle-shadow: 0 3px 14px rgba(31, 36, 24, 0.06);
    --elevated-shadow: 0 8px 24px rgba(31, 36, 24, 0.10);
}

/* Global typography & ambient palette canvas */
html, body, .stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"] {
    background-color: var(--app-bg) !important;
    background-image:
        radial-gradient(circle at 92% 8%, rgba(255, 234, 147, 0.28) 0%, transparent 36%),
        radial-gradient(circle at 10% 88%, rgba(141, 179, 85, 0.14) 0%, transparent 34%) !important;
    color: var(--ink-text) !important;
    font-family: "Inter", -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
}

/* Top navigation bar with tri-color brand stripe */
[data-testid="stHeader"] {
    background-color: rgba(255, 253, 245, 0.92) !important;
    backdrop-filter: blur(12px);
    border-top: 4px solid transparent;
    border-image: linear-gradient(90deg, #D90000 0%, #FFEA93 50%, #8DB355 100%) 1;
    border-bottom: 1px solid var(--brand-green-border);
}

[data-testid="stHeader"] button,
[data-testid="stHeader"] svg {
    color: var(--ink-text) !important;
}

[data-testid="stMainBlockContainer"] {
    padding-top: 1.65rem;
    padding-bottom: 6.75rem;
    max-width: 1140px;
}

h1 {
    font-size: 1.95rem !important;
    font-weight: 800 !important;
    letter-spacing: -0.03em !important;
    line-height: 1.18 !important;
    color: var(--ink-text) !important;
    margin-top: 0.2rem !important;
}

h2, h3, h4 {
    font-weight: 700 !important;
    letter-spacing: -0.015em !important;
    color: var(--ink-text) !important;
}

p, span, label, div {
    color: var(--ink-text);
}

a {
    color: var(--brand-red) !important;
    font-weight: 500;
    text-decoration-color: rgba(217, 0, 0, 0.35);
    transition: color 0.15s ease;
}

a:hover {
    color: var(--brand-red-dark) !important;
}

/* Branded TOGO header & sidebar badges */
.togo-eyebrow-row {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 0.5rem;
    margin-bottom: 0.35rem;
}

.togo-pill-brand {
    display: inline-flex;
    align-items: center;
    gap: 0.35rem;
    background: linear-gradient(135deg, #D90000 0%, #B00000 100%);
    color: #FFFFFF !important;
    font-weight: 800;
    font-size: 0.74rem;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    padding: 0.24rem 0.65rem;
    border-radius: 999px;
    box-shadow: 0 3px 10px var(--brand-red-glow);
}

.togo-pill-tag {
    display: inline-flex;
    align-items: center;
    background-color: var(--brand-yellow);
    color: var(--ink-text) !important;
    border: 1px solid var(--brand-green);
    font-weight: 600;
    font-size: 0.73rem;
    padding: 0.2rem 0.6rem;
    border-radius: 999px;
}

.togo-pill-rag {
    display: inline-flex;
    align-items: center;
    background-color: var(--brand-green-tint);
    color: var(--ink-text) !important;
    border: 1px solid var(--brand-green-border);
    font-weight: 600;
    font-size: 0.73rem;
    padding: 0.2rem 0.6rem;
    border-radius: 999px;
}

.togo-sidebar-brand {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 0.65rem;
    background: linear-gradient(135deg, #FFFFFF 0%, #FFFDF5 100%);
    border: 1.5px solid var(--brand-green);
    border-left: 5px solid var(--brand-red);
    border-radius: 14px;
    padding: 0.65rem 0.85rem;
    margin-bottom: 0.75rem;
    box-shadow: var(--subtle-shadow);
}

.togo-brand-badge {
    background: linear-gradient(135deg, #D90000 0%, #B00000 100%);
    color: #FFFFFF !important;
    font-weight: 800;
    font-size: 0.95rem;
    letter-spacing: 0.1em;
    padding: 0.24rem 0.65rem;
    border-radius: 8px;
    box-shadow: 0 3px 10px var(--brand-red-glow);
}

.togo-brand-sub {
    font-size: 0.78rem;
    font-weight: 600;
    color: var(--ink-text) !important;
    text-align: right;
    line-height: 1.25;
}

/* Custom minimal scrollbars */
::-webkit-scrollbar {
    width: 8px;
    height: 8px;
}
::-webkit-scrollbar-track {
    background: var(--brand-yellow-soft);
    border-radius: 999px;
}
::-webkit-scrollbar-thumb {
    background: var(--brand-green);
    border-radius: 999px;
}
::-webkit-scrollbar-thumb:hover {
    background: var(--brand-green-dark);
}

/* Sidebar workspace styling (#FFEA93 rich gradient surface) */
[data-testid="stSidebar"],
[data-testid="stSidebar"] > div:first-child {
    background: linear-gradient(180deg, #FFEA93 0%, #FFF2B8 100%) !important;
    border-right: 2px solid var(--brand-green);
}

[data-testid="stSidebarContent"] {
    padding: 1.1rem 0.9rem 2rem 0.9rem;
}

[data-testid="stSidebar"] h2 {
    font-size: 0.96rem !important;
    font-weight: 700 !important;
    letter-spacing: -0.01em;
    margin-top: 0.85rem;
    margin-bottom: 0.55rem;
    padding-bottom: 0.35rem;
    border-bottom: 1.5px solid rgba(141, 179, 85, 0.45);
    color: var(--ink-text) !important;
}

[data-testid="stSidebarCollapseButton"] button,
[data-testid="collapsedControl"] button {
    background-color: var(--card-bg) !important;
    color: var(--ink-text) !important;
    border: 1.5px solid var(--brand-green) !important;
    border-radius: 10px !important;
    box-shadow: var(--subtle-shadow);
}

[data-testid="stSidebarCollapseButton"] button:hover,
[data-testid="collapsedControl"] button:hover {
    border-color: var(--brand-red) !important;
    background-color: var(--brand-yellow) !important;
}

/* Conversation list container inside sidebar */
[data-testid="stSidebar"] [data-testid="stVerticalBlockBorderWrapper"] {
    background-color: var(--app-bg) !important;
    border: 1.5px solid var(--brand-green-border) !important;
    border-radius: 14px !important;
    box-shadow: var(--subtle-shadow);
    padding: 0.45rem;
}

/* Buttons: Primary (#D90000 / #FFFFFF) & Secondary (#FFFFFF / #1F2418 with #8DB355 border) */
.stButton > button,
.stDownloadButton > button {
    border-radius: 10px !important;
    font-weight: 600 !important;
    font-size: 0.88rem !important;
    padding: 0.48rem 0.9rem !important;
    min-height: 38px !important;
    transition: all 0.2s ease !important;
    box-shadow: 0 2px 6px rgba(31, 36, 24, 0.06) !important;
}

.stButton > button:focus-visible,
.stDownloadButton > button:focus-visible {
    outline: 2px solid var(--brand-red) !important;
    outline-offset: 2px !important;
}

.stButton > button[kind="primary"] {
    background: linear-gradient(135deg, #D90000 0%, #B80000 100%) !important;
    color: #FFFFFF !important;
    border: 1px solid var(--brand-red) !important;
}

.stButton > button[kind="primary"] p,
.stButton > button[kind="primary"] span,
.stButton > button[kind="primary"] svg {
    color: #FFFFFF !important;
    fill: #FFFFFF !important;
}

.stButton > button[kind="primary"]:hover:not(:disabled) {
    background: linear-gradient(135deg, #E60000 0%, #A60000 100%) !important;
    border-color: var(--brand-red-dark) !important;
    transform: translateY(-1px);
    box-shadow: 0 6px 18px var(--brand-red-glow) !important;
}

.stButton > button[kind="secondary"],
.stDownloadButton > button {
    background-color: var(--card-bg) !important;
    color: var(--ink-text) !important;
    border: 1.5px solid var(--brand-green-border) !important;
}

[data-testid="stSidebar"] .stButton > button[kind="secondary"] {
    background-color: var(--card-bg) !important;
    border: 1px solid rgba(141, 179, 85, 0.42) !important;
    justify-content: flex-start !important;
    text-align: left !important;
    font-weight: 500 !important;
}

.stButton > button[kind="secondary"]:hover:not(:disabled),
.stDownloadButton > button:hover:not(:disabled) {
    background-color: var(--brand-yellow) !important;
    border-color: var(--brand-red) !important;
    transform: translateY(-1px);
    box-shadow: 0 4px 12px rgba(217, 0, 0, 0.12) !important;
}

[data-testid="stSidebar"] .stButton > button[kind="secondary"]:hover:not(:disabled) {
    background-color: var(--brand-yellow-soft) !important;
    border-color: var(--brand-green) !important;
}

.stButton > button:disabled,
.stDownloadButton > button:disabled {
    opacity: 0.46 !important;
    cursor: not-allowed !important;
    transform: none !important;
}

/* Chat message cards: User (#FFEA93 + #D90000) & Assistant (#FFFFFF + #8DB355) */
[data-testid="stChatMessage"] {
    border-radius: 16px !important;
    padding: 1.05rem 1.25rem !important;
    margin-bottom: 1rem !important;
    border: 1.5px solid var(--subtle-border) !important;
    box-shadow: var(--subtle-shadow);
    transition: box-shadow 0.2s ease, transform 0.15s ease;
}

[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) {
    background: linear-gradient(135deg, #FFEA93 0%, #FFF4BE 100%) !important;
    border-color: rgba(217, 0, 0, 0.24) !important;
    border-right: 5px solid var(--brand-red) !important;
}

[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarAssistant"]) {
    background-color: var(--card-bg) !important;
    border-color: var(--brand-green-border) !important;
    border-left: 5px solid var(--brand-green) !important;
}

/* Chat avatars */
[data-testid="stChatMessageAvatarAssistant"] {
    background: linear-gradient(135deg, #8DB355 0%, #74983E 100%) !important;
    color: var(--ink-text) !important;
    border-radius: 10px !important;
    box-shadow: 0 2px 8px rgba(141, 179, 85, 0.35);
}

[data-testid="stChatMessageAvatarAssistant"] svg,
[data-testid="stChatMessageAvatarAssistant"] span {
    color: #FFFFFF !important;
    fill: #FFFFFF !important;
}

[data-testid="stChatMessageAvatarUser"] {
    background: linear-gradient(135deg, #D90000 0%, #B00000 100%) !important;
    color: #FFFFFF !important;
    border: 1px solid var(--brand-red) !important;
    border-radius: 10px !important;
    box-shadow: 0 2px 8px var(--brand-red-glow);
}

[data-testid="stChatMessageAvatarUser"] svg,
[data-testid="stChatMessageAvatarUser"] span {
    color: #FFFFFF !important;
    fill: #FFFFFF !important;
}

[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] p {
    line-height: 1.65;
    font-size: 0.96rem;
}

/* Chat input bar */
[data-testid="stBottom"],
[data-testid="stBottom"] > div {
    background-color: rgba(255, 253, 245, 0.96) !important;
    backdrop-filter: blur(10px);
    border-top: 1.5px solid var(--brand-green-border);
}

[data-testid="stChatInput"] {
    background-color: transparent !important;
}

[data-testid="stChatInput"] > div {
    background-color: var(--card-bg) !important;
    border: 2px solid var(--brand-green) !important;
    border-radius: 14px !important;
    box-shadow: var(--subtle-shadow);
    transition: border-color 0.2s ease, box-shadow 0.2s ease;
}

[data-testid="stChatInput"] > div:focus-within {
    border-color: var(--brand-red) !important;
    box-shadow: 0 0 0 4px var(--brand-red-tint) !important;
}

[data-testid="stChatInput"] textarea {
    background-color: var(--card-bg) !important;
    color: var(--ink-text) !important;
    caret-color: var(--brand-red) !important;
}

[data-testid="stChatInput"] textarea::placeholder {
    color: var(--ink-muted) !important;
}

[data-testid="stChatInputSubmitButton"] {
    background: linear-gradient(135deg, #D90000 0%, #B00000 100%) !important;
    color: #FFFFFF !important;
    border-radius: 10px !important;
    transition: filter 0.2s ease, transform 0.15s ease !important;
}

[data-testid="stChatInputSubmitButton"] svg {
    fill: #FFFFFF !important;
    color: #FFFFFF !important;
}

[data-testid="stChatInputSubmitButton"]:hover:not(:disabled) {
    filter: brightness(1.06);
    transform: scale(1.03);
}

/* Expanders & cards */
[data-testid="stExpander"] {
    background-color: var(--app-bg) !important;
    border: 1.5px solid var(--brand-green-border) !important;
    border-radius: 12px !important;
    box-shadow: 0 2px 8px rgba(31, 36, 24, 0.05);
    overflow: hidden;
    margin-bottom: 0.7rem;
}

[data-testid="stExpander"] summary {
    background-color: var(--card-bg) !important;
    color: var(--ink-text) !important;
    font-weight: 600 !important;
    padding: 0.62rem 0.92rem !important;
    border-radius: 12px !important;
    transition: background-color 0.18s ease;
}

[data-testid="stExpander"] summary:hover {
    background-color: var(--brand-green-tint) !important;
}

/* Form inputs, number inputs, textareas & select dropdowns */
[data-baseweb="input"] > div,
[data-baseweb="textarea"] > div,
[data-baseweb="select"] > div {
    background-color: var(--card-bg) !important;
    border: 1.5px solid var(--brand-green-border) !important;
    border-radius: 10px !important;
    color: var(--ink-text) !important;
    transition: border-color 0.2s ease, box-shadow 0.2s ease;
}

[data-baseweb="input"] input,
[data-baseweb="textarea"] textarea {
    color: var(--ink-text) !important;
    caret-color: var(--brand-red) !important;
}

[data-baseweb="input"] > div:focus-within,
[data-baseweb="textarea"] > div:focus-within,
[data-baseweb="select"] > div:focus-within {
    border-color: var(--brand-red) !important;
    box-shadow: 0 0 0 3px var(--brand-red-tint) !important;
}

[data-baseweb="popover"] ul,
[data-baseweb="menu"] {
    background-color: var(--card-bg) !important;
    border: 1.5px solid var(--brand-green) !important;
    border-radius: 10px !important;
    box-shadow: var(--elevated-shadow);
}

[data-baseweb="menu"] li:hover {
    background-color: var(--brand-yellow) !important;
}

/* File uploader */
[data-testid="stFileUploaderDropzone"] {
    background-color: var(--card-bg) !important;
    border: 2px dashed var(--brand-green) !important;
    border-radius: 12px !important;
    padding: 0.95rem !important;
    transition: background-color 0.2s ease, border-color 0.2s ease;
}

[data-testid="stFileUploaderDropzone"]:hover {
    background-color: var(--brand-green-tint) !important;
    border-color: var(--brand-red) !important;
}

[data-testid="stFileUploaderDropzone"] button {
    background-color: var(--brand-yellow) !important;
    color: var(--ink-text) !important;
    border: 1.5px solid var(--brand-green) !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
}

/* Sliders, checkboxes, toggles & progress bar */
[data-testid="stSlider"] [role="slider"] {
    background-color: var(--brand-red) !important;
    border-color: var(--brand-red) !important;
    box-shadow: 0 0 0 3px var(--brand-red-tint);
}

[data-testid="stProgress"] > div > div > div > div {
    background: linear-gradient(90deg, #8DB355 0%, #74983E 100%) !important;
    border-radius: 999px !important;
}

[data-testid="stProgress"] > div > div > div {
    background-color: var(--brand-yellow-soft) !important;
    border-radius: 999px !important;
}

input[type="checkbox"]:checked {
    accent-color: var(--brand-green) !important;
}

/* Metrics inside dashboard */
[data-testid="stMetric"] {
    background: linear-gradient(180deg, #FFFFFF 0%, #FFFDF5 100%);
    border: 1px solid var(--brand-green-border);
    border-top: 3px solid var(--brand-green);
    border-radius: 12px;
    padding: 0.58rem 0.78rem;
    box-shadow: 0 2px 6px rgba(31, 36, 24, 0.05);
}

[data-testid="stMetricLabel"] {
    color: var(--ink-muted) !important;
    font-weight: 600 !important;
}

[data-testid="stMetricValue"] {
    color: var(--ink-text) !important;
    font-weight: 800 !important;
}

/* Alerts & notifications */
[data-testid="stAlert"] {
    background-color: var(--card-bg) !important;
    color: var(--ink-text) !important;
    border: 1.5px solid var(--brand-green-border) !important;
    border-left: 5px solid var(--brand-green) !important;
    border-radius: 12px !important;
    box-shadow: var(--subtle-shadow);
}

[data-testid="stStatusWidget"] {
    background-color: var(--card-bg) !important;
    border: 1.5px solid var(--brand-green-border) !important;
    border-radius: 12px !important;
}

/* Code blocks */
code, pre, [data-testid="stCode"] {
    background-color: var(--code-bg) !important;
    color: var(--ink-text) !important;
    border: 1px solid rgba(141, 179, 85, 0.28);
    border-radius: 8px !important;
}

/* Responsive adjustments for tablet & mobile */
@media (max-width: 1024px) {
    [data-testid="stMainBlockContainer"] {
        padding-top: 1.35rem;
        padding-left: 1.25rem;
        padding-right: 1.25rem;
        padding-bottom: 5.5rem;
    }

    [data-testid="stMain"] [data-testid="stHorizontalBlock"] {
        flex-wrap: wrap !important;
        gap: 0.65rem !important;
    }
}

@media (max-width: 768px) {
    [data-testid="stMainBlockContainer"] {
        padding-top: 1.1rem;
        padding-left: 0.85rem;
        padding-right: 0.85rem;
        padding-bottom: 5.25rem;
    }

    h1 {
        font-size: 1.48rem !important;
    }

    [data-testid="stMain"] [data-testid="stHorizontalBlock"] > div {
        min-width: calc(50% - 0.35rem) !important;
        flex: 1 1 calc(50% - 0.35rem) !important;
    }

    [data-testid="stChatMessage"] {
        padding: 0.85rem 0.95rem !important;
        border-radius: 12px !important;
    }

    .stButton > button,
    .stDownloadButton > button {
        font-size: 0.84rem !important;
        padding: 0.45rem 0.7rem !important;
        min-height: 40px !important;
    }
}

@media (max-width: 480px) {
    h1 {
        font-size: 1.32rem !important;
    }

    [data-testid="stChatMessage"] {
        padding: 0.75rem 0.85rem !important;
    }
}
</style>
"""


def apply_sage_cream_theme() -> None:
    """Inject the TOGO custom frontend theme stylesheet across reruns."""
    st.markdown(SAGE_CREAM_CSS, unsafe_allow_html=True)
