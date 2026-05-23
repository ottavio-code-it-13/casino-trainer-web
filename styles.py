import streamlit as st

def inject_css():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;700&family=Lato:wght@300;400;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'Lato', sans-serif;
    }

    /* Hide Streamlit default elements */
    #MainMenu, footer, header { visibility: hidden; }
    .block-container { padding-top: 0 !important; max-width: 640px; }
    .stButton > button {
        font-family: 'Lato', sans-serif;
        border-radius: 10px;
        border: 1.5px solid #e8e0d0;
        background: white;
        color: #1a3d2b;
        transition: all 0.2s;
    }
    .stButton > button:hover {
        border-color: #1a5c3a;
        background: #f0f8f0;
        transform: translateY(-1px);
    }
    [data-testid="baseButton-primary"] > button,
    .stButton > button[kind="primary"] {
        background: #1a5c3a !important;
        color: white !important;
        border: none !important;
        font-weight: bold;
    }

    /* Header */
    .header {
        background: linear-gradient(135deg, #1a5c3a 0%, #0f3d28 100%);
        padding: 18px 20px 14px;
        color: white;
        margin: -1rem -1rem 0 -1rem;
        display: flex;
        justify-content: space-between;
        align-items: flex-start;
        box-shadow: 0 4px 20px rgba(0,0,0,0.2);
    }
    .header-sub { font-size: 10px; letter-spacing: 3px; opacity: 0.7; text-transform: uppercase; margin-bottom: 3px; }
    .header-title { font-family: 'Playfair Display', serif; font-size: 24px; font-weight: normal; letter-spacing: 1px; }
    .header-right { text-align: right; }
    .header-level { font-size: 11px; opacity: 0.7; margin-bottom: 2px; }
    .header-xp { font-size: 13px; margin-bottom: 4px; }
    .xp-bar { width: 100px; height: 6px; background: rgba(255,255,255,0.2); border-radius: 3px; margin-left: auto; }
    .xp-fill { height: 100%; background: #f0c040; border-radius: 3px; transition: width 0.5s; }

    /* Spacers */
    .spacer { height: 16px; }
    .spacer-sm { height: 10px; }

    /* Stat cards */
    .stat-card {
        background: white;
        border-radius: 12px;
        padding: 14px 10px;
        text-align: center;
        box-shadow: 0 2px 8px rgba(0,0,0,0.06);
        border: 1px solid #f0ebe0;
    }
    .stat-val { font-size: 20px; font-weight: bold; margin-bottom: 2px; }
    .stat-lbl { font-size: 11px; color: #888; }
    .green { color: #1a5c3a; }
    .red { color: #c0392b; }
    .gold { color: #8B6914; }

    /* Progress bar */
    .prog-bar { height: 8px; background: #f0ebe0; border-radius: 4px; overflow: hidden; }
    .prog-fill { height: 100%; border-radius: 4px; transition: width 0.6s; }

    /* Card box */
    .card-box {
        background: white;
        border-radius: 14px;
        padding: 18px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.06);
        border: 1px solid #f0ebe0;
        margin-bottom: 12px;
    }

    /* Menu item */
    .menu-item {
        background: white;
        border: 1.5px solid #e8e0d0;
        border-radius: 12px;
        padding: 14px 16px;
        display: flex;
        align-items: center;
        gap: 14px;
        margin-bottom: 2px;
    }

    /* Lesson card */
    .lesson-card {
        background: white;
        border-radius: 14px;
        padding: 20px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.06);
        border: 1px solid #f0ebe0;
    }

    /* Tip box */
    .tip-box {
        background: #f0f8f0;
        border: 1px solid #c8e6c9;
        border-radius: 10px;
        padding: 14px;
        margin-top: 14px;
    }

    /* Dark box */
    .dark-box {
        background: #1a3d2b;
        border-radius: 12px;
        padding: 16px;
        margin-top: 14px;
        color: white;
    }

    /* Strategy row */
    .strat-row {
        display: flex;
        justify-content: space-between;
        align-items: center;
        border-radius: 8px;
        padding: 10px 14px;
        margin-bottom: 6px;
        border: 1px solid;
    }

    /* BJ Table */
    .bj-table {
        background: linear-gradient(160deg, #1a5c3a, #0f3d28);
        border-radius: 16px;
        padding: 20px 16px;
        margin-bottom: 16px;
        min-height: 220px;
        box-shadow: inset 0 2px 20px rgba(0,0,0,0.3);
    }
    .bj-label {
        color: rgba(255,255,255,0.6);
        font-size: 12px;
        margin-bottom: 8px;
        letter-spacing: 1px;
    }
    .bj-divider {
        border-top: 1px solid rgba(255,255,255,0.1);
        margin: 14px 0;
    }
    .hand { display: flex; gap: 6px; flex-wrap: wrap; }

    /* Cards */
    .card {
        width: 58px;
        height: 82px;
        border-radius: 9px;
        background: white;
        border: 1.5px solid #e0d8cc;
        box-shadow: 0 3px 12px rgba(0,0,0,0.15);
        display: inline-flex;
        flex-direction: column;
        justify-content: space-between;
        padding: 5px 7px;
        font-family: 'Playfair Display', serif;
        font-weight: bold;
        user-select: none;
    }
    .card-red { color: #c0392b; }
    .card-black { color: #1a1a2e; }
    .card-hidden {
        background: linear-gradient(135deg, #1a5c3a 25%, #0f3d28 75%);
        border: 2px solid #2d7a50;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        font-size: 28px;
    }
    .card-top { font-size: 14px; line-height: 1; }
    .card-suit { font-size: 20px; text-align: center; line-height: 1; }
    .card-bot { font-size: 14px; line-height: 1; align-self: flex-end; transform: rotate(180deg); }

    /* Hint box */
    .hint-box {
        background: #fff8e1;
        border: 1px solid #f0c040;
        border-radius: 10px;
        padding: 12px;
        margin-bottom: 12px;
    }

    /* Chip badge */
    .chip-badge {
        background: #1a5c3a;
        color: white;
        border-radius: 20px;
        padding: 6px 14px;
        font-size: 14px;
        text-align: center;
        margin-top: 14px;
    }

    /* Position badge */
    .pos-badge {
        background: #1a3d2b;
        color: white;
        border-radius: 6px;
        padding: 3px 8px;
        font-size: 12px;
        font-family: monospace;
    }

    /* Quiz neutral option */
    .quiz-opt-neutral {
        background: #f5f0e8;
        border: 1.5px solid #e8e0d0;
        border-radius: 10px;
        padding: 12px 16px;
        font-size: 14px;
        color: #888;
        margin-bottom: 8px;
    }
    </style>
    """, unsafe_allow_html=True)
