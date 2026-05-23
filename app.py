import streamlit as st
import random
from data import BJ_LESSONS, POKER_LESSONS, POKER_HANDS, POKER_POSITIONS, QUIZ
from blackjack import fresh_deck, hand_total, is_bust, is_blackjack, basic_strategy_advice
from styles import inject_css

# ── PAGE CONFIG ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Casino Academy",
    page_icon="🎰",
    layout="centered",
    initial_sidebar_state="collapsed"
)

inject_css()

# ── SESSION STATE INIT ────────────────────────────────────────────────────────
def init_state():
    defaults = {
        "tab": "home",
        "bj_sub": None,
        "poker_sub": None,
        "bj_lessons_done": [],
        "poker_lessons_done": [],
        "xp": 0,
        "level": 1,
        "bj_chips": 500,
        "bj_wins": 0,
        "bj_losses": 0,
        "quiz_score": 0,
        "quiz_total": 0,
        # Blackjack simulator state
        "bj_phase": "bet",       # bet | play | done
        "bj_deck": [],
        "bj_player": [],
        "bj_dealer": [],
        "bj_bet": 25,
        "bj_result": "",
        "bj_hint": None,
        "bj_show_hint": False,
        "bj_msg": "",
        # Quiz state
        "quiz_order": [],
        "quiz_idx": 0,
        "quiz_selected": None,
        "quiz_current_score": 0,
        "quiz_done": False,
        # Lesson detail
        "bj_lesson_idx": None,
        "poker_lesson_idx": None,
        "poker_hand_expanded": None,
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

init_state()

def add_xp(amount):
    st.session_state.xp += amount
    st.session_state.level = (st.session_state.xp // 100) + 1

def level_label():
    labels = ["", "Novizio", "Apprendista", "Studente", "Esperto", "Master"]
    return labels[min(st.session_state.level, 5)]

# ── CARD RENDERING ────────────────────────────────────────────────────────────
def render_card(card, hidden=False):
    if hidden:
        return '<div class="card card-hidden">🂠</div>'
    suit = card["suit"]
    val = card["val"]
    red = suit in ["♥", "♦"]
    color = "card-red" if red else "card-black"
    return f'<div class="card {color}"><span class="card-top">{val}</span><span class="card-suit">{suit}</span><span class="card-bot">{val}</span></div>'

def render_hand(cards, hide_second=False):
    html = '<div class="hand">'
    for i, c in enumerate(cards):
        html += render_card(c, hidden=(hide_second and i == 1))
    html += "</div>"
    return html

# ── HEADER ────────────────────────────────────────────────────────────────────
xp_pct = min((st.session_state.xp % 100), 100)
st.markdown(f"""
<div class="header">
  <div class="header-left">
    <div class="header-sub">Casino Academy</div>
    <div class="header-title">♠ Scuola di Gioco</div>
  </div>
  <div class="header-right">
    <div class="header-level">Livello {st.session_state.level} · {level_label()}</div>
    <div class="header-xp">✨ {st.session_state.xp} XP</div>
    <div class="xp-bar"><div class="xp-fill" style="width:{xp_pct}%"></div></div>
  </div>
</div>
""", unsafe_allow_html=True)

# ── NAV ───────────────────────────────────────────────────────────────────────
cols = st.columns(4)
nav_items = [("home", "🏠", "Home"), ("blackjack", "🃏", "Blackjack"),
             ("poker", "♠️", "Poker"), ("quiz", "📝", "Quiz")]
for col, (tid, icon, label) in zip(cols, nav_items):
    with col:
        active = "nav-btn-active" if st.session_state.tab == tid else "nav-btn"
        if st.button(f"{icon}\n{label}", key=f"nav_{tid}", use_container_width=True):
            st.session_state.tab = tid
            st.session_state.bj_sub = None
            st.session_state.poker_sub = None
            st.session_state.bj_lesson_idx = None
            st.session_state.poker_lesson_idx = None
            st.rerun()

st.markdown('<div class="spacer"></div>', unsafe_allow_html=True)

# ════════════════════════════════════════════════════════════════════════════════
# HOME TAB
# ════════════════════════════════════════════════════════════════════════════════
if st.session_state.tab == "home":
    st.markdown('<div style="text-align:center;padding:10px 0 20px"><div style="font-size:52px">🎰</div></div>', unsafe_allow_html=True)
    st.markdown('<h2 style="text-align:center;font-weight:normal;color:#1a3d2b">Benvenuto, Giocatore</h2>', unsafe_allow_html=True)
    st.markdown('<p style="text-align:center;color:#5a6a5e;font-size:14px">Impara, pratica, vinci — in sessioni da 5-10 minuti</p>', unsafe_allow_html=True)

    # Stats
    c1, c2, c3 = st.columns(3)
    bj_pct = int(len(st.session_state.bj_lessons_done) / len(BJ_LESSONS) * 100)
    pk_pct = int(len(st.session_state.poker_lessons_done) / len(POKER_LESSONS) * 100)
    q_pct = int(st.session_state.quiz_score / max(st.session_state.quiz_total, 1) * 100) if st.session_state.quiz_total > 0 else 0

    with c1:
        st.markdown(f'<div class="stat-card"><div class="stat-val green">{len(st.session_state.bj_lessons_done)}/{len(BJ_LESSONS)}</div><div class="stat-lbl">Lezioni BJ</div></div>', unsafe_allow_html=True)
    with c2:
        st.markdown(f'<div class="stat-card"><div class="stat-val red">€{st.session_state.bj_chips}</div><div class="stat-lbl">Chip BJ</div></div>', unsafe_allow_html=True)
    with c3:
        st.markdown(f'<div class="stat-card"><div class="stat-val gold">{"—" if st.session_state.quiz_total == 0 else f"{q_pct}%"}</div><div class="stat-lbl">Quiz</div></div>', unsafe_allow_html=True)

    st.markdown('<div class="spacer-sm"></div>', unsafe_allow_html=True)

    # Progress bars
    st.markdown('<div class="card-box"><h4 style="margin:0 0 14px;color:#1a3d2b">📊 Progressi</h4>', unsafe_allow_html=True)
    for label, pct, color in [("Blackjack", bj_pct, "#1a5c3a"), ("Poker", pk_pct, "#8B1A1A"), ("Quiz", q_pct, "#8B6914")]:
        st.markdown(f"""
        <div style="margin-bottom:12px">
          <div style="display:flex;justify-content:space-between;font-size:13px;margin-bottom:4px">
            <span>{label}</span><span style="color:{color};font-weight:bold">{pct}%</span>
          </div>
          <div class="prog-bar"><div class="prog-fill" style="width:{pct}%;background:{color}"></div></div>
        </div>""", unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="spacer-sm"></div>', unsafe_allow_html=True)

    # Quick start buttons
    c1, c2 = st.columns(2)
    with c1:
        if st.button("🃏 Impara Blackjack", use_container_width=True, key="home_bj"):
            st.session_state.tab = "blackjack"; st.rerun()
        if st.button("📝 Quiz Rapido", use_container_width=True, key="home_quiz"):
            st.session_state.tab = "quiz"; st.rerun()
    with c2:
        if st.button("♠️ Impara Poker", use_container_width=True, key="home_pk"):
            st.session_state.tab = "poker"; st.rerun()
        if st.button("🎮 Gioca Subito", use_container_width=True, key="home_sim"):
            st.session_state.tab = "blackjack"
            st.session_state.bj_sub = "simulator"
            st.rerun()

# ════════════════════════════════════════════════════════════════════════════════
# BLACKJACK TAB
# ════════════════════════════════════════════════════════════════════════════════
elif st.session_state.tab == "blackjack":
    st.markdown('<h2 style="color:#1a3d2b;font-weight:normal">🃏 Blackjack</h2>', unsafe_allow_html=True)

    # ── Sub-menu ──
    if st.session_state.bj_sub is None and st.session_state.bj_lesson_idx is None:
        for sid, icon, label, desc in [
            ("lessons", "📖", "Lezioni", f"{len(st.session_state.bj_lessons_done)}/{len(BJ_LESSONS)} completate"),
            ("strategy", "📋", "Tabella Strategia", "Guida visiva alle mosse ottimali"),
            ("simulator", "🎮", "Simulatore", f"Chip disponibili: €{st.session_state.bj_chips}"),
        ]:
            col1, col2 = st.columns([5, 1])
            with col1:
                st.markdown(f'<div class="menu-item"><span style="font-size:24px">{icon}</span><div><b style="color:#1a3d2b">{label}</b><br><span style="font-size:12px;color:#888">{desc}</span></div></div>', unsafe_allow_html=True)
            with col2:
                if st.button("›", key=f"bj_{sid}", use_container_width=True):
                    st.session_state.bj_sub = sid; st.rerun()

    # ── LESSONS ──
    elif st.session_state.bj_sub == "lessons":
        if st.session_state.bj_lesson_idx is None:
            if st.button("← Blackjack", key="back_bj_lessons"):
                st.session_state.bj_sub = None; st.rerun()
            st.markdown('<h3 style="font-weight:normal;color:#1a3d2b">Lezioni Blackjack</h3>', unsafe_allow_html=True)
            for i, lesson in enumerate(BJ_LESSONS):
                done = i in st.session_state.bj_lessons_done
                bg = "#f0f8f0" if done else "white"
                border = "#c8e6c9" if done else "#e8e0d0"
                check = "✓" if done else "›"
                c1, c2 = st.columns([5, 1])
                with c1:
                    st.markdown(f'<div class="menu-item" style="background:{bg};border-color:{border}"><span style="font-size:20px">{lesson["icon"]}</span><b style="color:#1a3d2b">{lesson["title"]}</b></div>', unsafe_allow_html=True)
                with c2:
                    if st.button(check, key=f"bj_lesson_{i}"):
                        st.session_state.bj_lesson_idx = i; st.rerun()
        else:
            i = st.session_state.bj_lesson_idx
            lesson = BJ_LESSONS[i]
            done = i in st.session_state.bj_lessons_done
            if st.button("← Torna alle lezioni", key="back_bj_lesson_detail"):
                st.session_state.bj_lesson_idx = None; st.rerun()
            st.markdown(f'<div class="lesson-card"><div style="font-size:40px;margin-bottom:8px">{lesson["icon"]}</div><h3 style="color:#1a3d2b;margin:0 0 12px">{lesson["title"]}</h3><p style="color:#444;line-height:1.7;font-size:15px">{lesson["content"]}</p><div class="tip-box"><b style="color:#1a5c3a;font-size:13px">💡 Consiglio Pro</b><p style="margin:6px 0 0;color:#2d5a3d;font-size:14px">{lesson["tip"]}</p></div></div>', unsafe_allow_html=True)
            if not done:
                if st.button("✓ Lezione completata (+15 XP)", key="bj_complete_lesson", use_container_width=True, type="primary"):
                    st.session_state.bj_lessons_done.append(i)
                    add_xp(15)
                    st.rerun()
            else:
                st.success("✓ Lezione già completata!")

    # ── STRATEGY ──
    elif st.session_state.bj_sub == "strategy":
        if st.button("← Blackjack", key="back_bj_strat"):
            st.session_state.bj_sub = None; st.rerun()
        st.markdown('<h3 style="font-weight:normal;color:#1a3d2b">📋 Strategia di Base</h3>', unsafe_allow_html=True)
        st.markdown('<p style="font-size:13px;color:#666">Guida rapida alle mosse ottimali. Stampala e portala con te!</p>', unsafe_allow_html=True)

        situations = [
            ("17+", "STAI", "#1a5c3a", "#e8f5e9"),
            ("13-16 vs banco 2-6", "STAI", "#1a5c3a", "#e8f5e9"),
            ("12 vs banco 4-6", "STAI", "#1a5c3a", "#e8f5e9"),
            ("11", "RADDOPPIA", "#8B6914", "#fff8e1"),
            ("10 vs banco 2-9", "RADDOPPIA", "#8B6914", "#fff8e1"),
            ("9 vs banco 3-6", "RADDOPPIA", "#8B6914", "#fff8e1"),
            ("8 o meno", "PESCA", "#8B1A1A", "#fbe9e7"),
            ("12-16 vs banco 7+", "PESCA", "#8B1A1A", "#fbe9e7"),
            ("AA o 88", "DIVIDI", "#1a3d8b", "#e8eaf6"),
            ("Mai i 10!", "STAI SEMPRE", "#1a5c3a", "#e8f5e9"),
        ]
        html = ""
        for hand, action, color, bg in situations:
            html += f'<div class="strat-row" style="background:{bg};border-color:{color}33"><span style="font-size:13px;color:#333">{hand}</span><span style="font-size:12px;font-weight:bold;color:{color};letter-spacing:1px">{action}</span></div>'
        st.markdown(html, unsafe_allow_html=True)
        st.markdown('<div class="dark-box"><b style="font-size:13px">🎯 La regola d\'oro</b><p style="margin:8px 0 0;font-size:13px;opacity:0.9;line-height:1.6">Quando il banco mostra 2-6, è in svantaggio. Lascia che sia lui a sballare — non rischiare inutilmente.</p></div>', unsafe_allow_html=True)

    # ── SIMULATOR ──
    elif st.session_state.bj_sub == "simulator":
        if st.button("← Blackjack", key="back_bj_sim"):
            st.session_state.bj_sub = None; st.rerun()

        col_title, col_chips = st.columns([3, 1])
        with col_title:
            st.markdown('<h3 style="font-weight:normal;color:#1a3d2b">🎮 Simulatore</h3>', unsafe_allow_html=True)
        with col_chips:
            st.markdown(f'<div class="chip-badge">💰 €{st.session_state.bj_chips}</div>', unsafe_allow_html=True)

        phase = st.session_state.bj_phase

        # ── TABLE ──
        dealer_html = render_hand(st.session_state.bj_dealer, hide_second=(phase == "play"))
        player_html = render_hand(st.session_state.bj_player)
        dealer_score = "" if phase == "play" else (f" · {hand_total(st.session_state.bj_dealer)}" if st.session_state.bj_dealer else "")
        player_score = f" · {hand_total(st.session_state.bj_player)}" if st.session_state.bj_player else ""

        st.markdown(f"""
        <div class="bj-table">
          <div class="bj-label">BANCO{dealer_score}</div>
          {dealer_html}
          <div class="bj-divider"></div>
          <div class="bj-label">TU{player_score}</div>
          {player_html}
        </div>
        """, unsafe_allow_html=True)

        # Hint
        if st.session_state.bj_show_hint and st.session_state.bj_hint:
            h = st.session_state.bj_hint
            st.markdown(f'<div class="hint-box"><b style="color:#8B6914;font-size:13px">💡 Consiglio: {h["action"]}</b><p style="margin:6px 0 0;font-size:13px;color:#666">{h["reason"]}</p></div>', unsafe_allow_html=True)

        if st.session_state.bj_msg:
            st.warning(st.session_state.bj_msg)

        if st.session_state.bj_result:
            res = st.session_state.bj_result
            if "Vinci" in res or "Blackjack" in res:
                st.success(res)
            elif "Pareggio" in res:
                st.warning(res)
            else:
                st.error(res)

        # ── BET PHASE ──
        if phase == "bet":
            st.markdown('<div class="spacer-sm"></div>', unsafe_allow_html=True)
            st.markdown("**Scegli la puntata:**")
            bet_cols = st.columns(4)
            for col, val in zip(bet_cols, [10, 25, 50, 100]):
                with col:
                    label = f"**€{val}**" if st.session_state.bj_bet == val else f"€{val}"
                    if st.button(label, key=f"bet_{val}", use_container_width=True):
                        st.session_state.bj_bet = min(val, st.session_state.bj_chips)
                        st.rerun()
            st.markdown(f"*Puntata selezionata: €{st.session_state.bj_bet}*")

            if st.button("🃏 Dai le carte", use_container_width=True, type="primary", key="deal_btn"):
                bet = st.session_state.bj_bet
                if bet > st.session_state.bj_chips:
                    st.session_state.bj_msg = "Chip insufficienti!"
                else:
                    deck = fresh_deck()
                    pc = [deck.pop(), deck.pop()]
                    dc = [deck.pop(), deck.pop()]
                    st.session_state.bj_deck = deck
                    st.session_state.bj_player = pc
                    st.session_state.bj_dealer = dc
                    st.session_state.bj_phase = "play"
                    st.session_state.bj_result = ""
                    st.session_state.bj_hint = None
                    st.session_state.bj_show_hint = False
                    st.session_state.bj_msg = ""
                    if is_blackjack(pc):
                        # Auto-resolve blackjack
                        while hand_total(dc) < 17:
                            dc.append(deck.pop())
                        st.session_state.bj_dealer = dc
                        pt = hand_total(pc); dt = hand_total(dc)
                        if is_blackjack(dc):
                            res = "🤝 Entrambi Blackjack! Pareggio"
                            st.session_state.bj_chips += 0
                        else:
                            res = "🎉 Blackjack! +150%"
                            st.session_state.bj_chips += int(bet * 1.5)
                        st.session_state.bj_result = res
                        st.session_state.bj_phase = "done"
                st.rerun()

        # ── PLAY PHASE ──
        elif phase == "play":
            c1, c2 = st.columns(2)
            with c1:
                if st.button("🃏 Pesca (Hit)", use_container_width=True, key="hit_btn"):
                    deck = st.session_state.bj_deck
                    pc = st.session_state.bj_player + [deck.pop()]
                    st.session_state.bj_player = pc
                    st.session_state.bj_deck = deck
                    st.session_state.bj_hint = None
                    st.session_state.bj_show_hint = False
                    if is_bust(pc):
                        st.session_state.bj_result = "💥 Hai sballato! Perdi"
                        st.session_state.bj_chips -= st.session_state.bj_bet
                        st.session_state.bj_losses += 1
                        st.session_state.bj_phase = "done"
                    st.rerun()
            with c2:
                if st.button("✋ Stai (Stand)", use_container_width=True, key="stand_btn"):
                    dc = list(st.session_state.bj_dealer)
                    deck = list(st.session_state.bj_deck)
                    while hand_total(dc) < 17:
                        dc.append(deck.pop())
                    st.session_state.bj_dealer = dc
                    st.session_state.bj_deck = deck
                    pt = hand_total(st.session_state.bj_player)
                    dt = hand_total(dc)
                    bet = st.session_state.bj_bet
                    if is_bust(dc):
                        res = "💰 Banco sballato! Vinci!"
                        st.session_state.bj_chips += bet
                        st.session_state.bj_wins += 1
                    elif pt > dt:
                        res = "✅ Vinci!"
                        st.session_state.bj_chips += bet
                        st.session_state.bj_wins += 1
                    elif pt == dt:
                        res = "🤝 Pareggio (Push)"
                    else:
                        res = "❌ Perdi"
                        st.session_state.bj_chips -= bet
                        st.session_state.bj_losses += 1
                    st.session_state.bj_result = res
                    st.session_state.bj_phase = "done"
                    add_xp(5)
                    st.rerun()

            if len(st.session_state.bj_player) == 2:
                bet = st.session_state.bj_bet
                if st.button(f"💰 Raddoppia (€{bet * 2})", use_container_width=True, key="double_btn"):
                    if bet > st.session_state.bj_chips - bet:
                        st.session_state.bj_msg = "Chip insufficienti per raddoppiare!"
                    else:
                        deck = list(st.session_state.bj_deck)
                        pc = st.session_state.bj_player + [deck.pop()]
                        new_bet = bet * 2
                        st.session_state.bj_bet = new_bet
                        st.session_state.bj_player = pc
                        dc = list(st.session_state.bj_dealer)
                        while hand_total(dc) < 17:
                            dc.append(deck.pop())
                        st.session_state.bj_dealer = dc
                        st.session_state.bj_deck = deck
                        pt = hand_total(pc); dt = hand_total(dc)
                        if is_bust(pc):
                            res = "💥 Sballato dopo il doppio! Perdi"
                            st.session_state.bj_chips -= new_bet
                            st.session_state.bj_losses += 1
                        elif is_bust(dc):
                            res = "💰 Banco sballato! Vinci!"
                            st.session_state.bj_chips += new_bet
                            st.session_state.bj_wins += 1
                        elif pt > dt:
                            res = "✅ Vinci il doppio!"
                            st.session_state.bj_chips += new_bet
                            st.session_state.bj_wins += 1
                        elif pt == dt:
                            res = "🤝 Pareggio"
                        else:
                            res = "❌ Perdi"
                            st.session_state.bj_chips -= new_bet
                            st.session_state.bj_losses += 1
                        st.session_state.bj_result = res
                        st.session_state.bj_phase = "done"
                    st.rerun()

            if st.button("💡 Suggerimento strategia", use_container_width=True, key="hint_btn"):
                h = basic_strategy_advice(st.session_state.bj_player, st.session_state.bj_dealer[0])
                st.session_state.bj_hint = h
                st.session_state.bj_show_hint = True
                st.rerun()

        # ── DONE PHASE ──
        elif phase == "done":
            if st.button("▶ Nuova mano", use_container_width=True, type="primary", key="new_hand_btn"):
                st.session_state.bj_phase = "bet"
                st.session_state.bj_player = []
                st.session_state.bj_dealer = []
                st.session_state.bj_result = ""
                st.session_state.bj_hint = None
                st.session_state.bj_show_hint = False
                st.session_state.bj_msg = ""
                st.session_state.bj_bet = min(st.session_state.bj_bet, st.session_state.bj_chips)
                if len(st.session_state.bj_deck) < 15:
                    st.session_state.bj_deck = fresh_deck()
                st.rerun()

# ════════════════════════════════════════════════════════════════════════════════
# POKER TAB
# ════════════════════════════════════════════════════════════════════════════════
elif st.session_state.tab == "poker":
    st.markdown('<h2 style="color:#1a3d2b;font-weight:normal">♠️ Poker</h2>', unsafe_allow_html=True)

    if st.session_state.poker_sub is None and st.session_state.poker_lesson_idx is None:
        for sid, icon, label, desc in [
            ("lessons", "📖", "Lezioni", f"{len(st.session_state.poker_lessons_done)}/{len(POKER_LESSONS)} completate"),
            ("hands", "🤲", "Le Mani del Poker", "Dal Royal Flush alla carta alta"),
            ("positions", "📍", "Le Posizioni", "Dove siedere e come giocare"),
        ]:
            c1, c2 = st.columns([5, 1])
            with c1:
                st.markdown(f'<div class="menu-item"><span style="font-size:24px">{icon}</span><div><b style="color:#1a3d2b">{label}</b><br><span style="font-size:12px;color:#888">{desc}</span></div></div>', unsafe_allow_html=True)
            with c2:
                if st.button("›", key=f"pk_{sid}"):
                    st.session_state.poker_sub = sid; st.rerun()

    elif st.session_state.poker_sub == "lessons":
        if st.session_state.poker_lesson_idx is None:
            if st.button("← Poker", key="back_pk_lessons"):
                st.session_state.poker_sub = None; st.rerun()
            st.markdown('<h3 style="font-weight:normal;color:#1a3d2b">Lezioni Poker</h3>', unsafe_allow_html=True)
            for i, lesson in enumerate(POKER_LESSONS):
                done = i in st.session_state.poker_lessons_done
                bg = "#f0f8f0" if done else "white"
                border = "#c8e6c9" if done else "#e8e0d0"
                check = "✓" if done else "›"
                c1, c2 = st.columns([5, 1])
                with c1:
                    st.markdown(f'<div class="menu-item" style="background:{bg};border-color:{border}"><span style="font-size:20px">{lesson["icon"]}</span><b style="color:#1a3d2b">{lesson["title"]}</b></div>', unsafe_allow_html=True)
                with c2:
                    if st.button(check, key=f"pk_lesson_{i}"):
                        st.session_state.poker_lesson_idx = i; st.rerun()
        else:
            i = st.session_state.poker_lesson_idx
            lesson = POKER_LESSONS[i]
            done = i in st.session_state.poker_lessons_done
            if st.button("← Torna alle lezioni", key="back_pk_lesson_detail"):
                st.session_state.poker_lesson_idx = None; st.rerun()
            st.markdown(f'<div class="lesson-card"><div style="font-size:40px;margin-bottom:8px">{lesson["icon"]}</div><h3 style="color:#1a3d2b;margin:0 0 12px">{lesson["title"]}</h3><p style="color:#444;line-height:1.7;font-size:15px">{lesson["content"]}</p><div class="tip-box"><b style="color:#1a5c3a;font-size:13px">💡 Consiglio Pro</b><p style="margin:6px 0 0;color:#2d5a3d;font-size:14px">{lesson["tip"]}</p></div></div>', unsafe_allow_html=True)
            if not done:
                if st.button("✓ Lezione completata (+15 XP)", use_container_width=True, type="primary", key="pk_complete"):
                    st.session_state.poker_lessons_done.append(i)
                    add_xp(15)
                    st.rerun()
            else:
                st.success("✓ Lezione già completata!")

    elif st.session_state.poker_sub == "hands":
        if st.button("← Poker", key="back_pk_hands"):
            st.session_state.poker_sub = None; st.rerun()
        st.markdown('<h3 style="font-weight:normal;color:#1a3d2b">🤲 Le Mani del Poker</h3>', unsafe_allow_html=True)
        st.markdown('<p style="font-size:12px;color:#888">Dalla più forte alla più debole — espandi per i dettagli</p>', unsafe_allow_html=True)
        for i, hand in enumerate(POKER_HANDS):
            with st.expander(f"#{i+1} {hand['emoji']} {hand['name']}"):
                st.markdown(f"<p style='font-size:14px;color:#444;line-height:1.6'>{hand['desc']}</p>", unsafe_allow_html=True)

    elif st.session_state.poker_sub == "positions":
        if st.button("← Poker", key="back_pk_pos"):
            st.session_state.poker_sub = None; st.rerun()
        st.markdown('<h3 style="font-weight:normal;color:#1a3d2b">📍 Le Posizioni al Tavolo</h3>', unsafe_allow_html=True)
        for pos in POKER_POSITIONS:
            st.markdown(f"""
            <div class="card-box" style="margin-bottom:10px">
              <div style="display:flex;align-items:center;gap:10px;margin-bottom:8px">
                <span class="pos-badge">{pos['short']}</span>
                <b style="color:#1a3d2b;font-size:14px">{pos['name']}</b>
              </div>
              <p style="margin:0;font-size:13px;color:#555;line-height:1.6">{pos['desc']}</p>
            </div>""", unsafe_allow_html=True)
        st.markdown('<div class="dark-box"><b style="font-size:13px">⚡ Regola fondamentale</b><p style="margin:8px 0 0;font-size:13px;opacity:0.9;line-height:1.6">In late position puoi giocare il doppio delle mani rispetto all\'early position. L\'informazione vale quanto le carte!</p></div>', unsafe_allow_html=True)

# ════════════════════════════════════════════════════════════════════════════════
# QUIZ TAB
# ════════════════════════════════════════════════════════════════════════════════
elif st.session_state.tab == "quiz":
    # Init quiz order once
    if not st.session_state.quiz_order:
        order = list(range(len(QUIZ)))
        random.shuffle(order)
        st.session_state.quiz_order = order[:6]
        st.session_state.quiz_idx = 0
        st.session_state.quiz_selected = None
        st.session_state.quiz_current_score = 0
        st.session_state.quiz_done = False

    if st.session_state.quiz_done:
        score = st.session_state.quiz_current_score
        total = len(st.session_state.quiz_order)
        pct = int(score / total * 100)
        emoji = "🏆" if pct >= 80 else "👍" if pct >= 60 else "📚"
        msg = "Ottimo! Sei sulla strada giusta." if pct >= 80 else "Buono! Ripassa le lezioni per migliorare." if pct >= 60 else "Torna alle lezioni e riprova!"
        st.markdown(f'<div style="text-align:center;padding:24px 0"><div style="font-size:56px">{emoji}</div><h2 style="color:#1a3d2b;font-weight:normal">Quiz completato!</h2><div style="font-size:40px;font-weight:bold;color:#1a5c3a">{score}/{total}</div><p style="color:#666;font-size:16px">{msg}</p></div>', unsafe_allow_html=True)
        if st.button("🔄 Ricomincia il Quiz", use_container_width=True, type="primary", key="restart_quiz"):
            order = list(range(len(QUIZ)))
            random.shuffle(order)
            st.session_state.quiz_order = order[:6]
            st.session_state.quiz_idx = 0
            st.session_state.quiz_selected = None
            st.session_state.quiz_current_score = 0
            st.session_state.quiz_done = False
            st.rerun()
    else:
        qi = st.session_state.quiz_idx
        order = st.session_state.quiz_order
        q = QUIZ[order[qi]]
        total = len(order)

        # Header
        col1, col2 = st.columns([4, 1])
        with col1:
            st.markdown('<h2 style="color:#1a3d2b;font-weight:normal">📝 Quiz</h2>', unsafe_allow_html=True)
        with col2:
            st.markdown(f'<p style="color:#888;font-size:13px;margin-top:20px">{qi+1}/{total}</p>', unsafe_allow_html=True)

        # Progress
        pct = int(qi / total * 100)
        st.markdown(f'<div class="prog-bar"><div class="prog-fill" style="width:{pct}%;background:#1a5c3a"></div></div>', unsafe_allow_html=True)
        st.markdown('<div class="spacer-sm"></div>', unsafe_allow_html=True)

        # Question
        st.markdown(f'<div class="card-box"><p style="font-size:16px;color:#1a1a1a;line-height:1.5;margin:0">{q["q"]}</p></div>', unsafe_allow_html=True)
        st.markdown('<div class="spacer-sm"></div>', unsafe_allow_html=True)

        selected = st.session_state.quiz_selected

        # Options
        for i, opt in enumerate(q["opts"]):
            if selected is None:
                if st.button(opt, key=f"quiz_opt_{i}", use_container_width=True):
                    st.session_state.quiz_selected = i
                    if i == q["correct"]:
                        st.session_state.quiz_current_score += 1
                    st.rerun()
            else:
                if i == q["correct"]:
                    st.success(f"✓ {opt}")
                elif i == selected:
                    st.error(f"✗ {opt}")
                else:
                    st.markdown(f'<div class="quiz-opt-neutral">{opt}</div>', unsafe_allow_html=True)

        if selected is not None:
            st.markdown(f'<div class="hint-box"><b style="color:#8B6914;font-size:13px">📖 Spiegazione</b><p style="margin:6px 0 0;font-size:13px;color:#555;line-height:1.6">{q["exp"]}</p></div>', unsafe_allow_html=True)
            btn_label = "Vedi risultato →" if qi + 1 >= total else "Prossima domanda →"
            if st.button(btn_label, use_container_width=True, type="primary", key="next_q"):
                if qi + 1 >= total:
                    xp_gained = st.session_state.quiz_current_score * 10
                    add_xp(xp_gained)
                    st.session_state.quiz_score += st.session_state.quiz_current_score
                    st.session_state.quiz_total += total
                    st.session_state.quiz_done = True
                else:
                    st.session_state.quiz_idx += 1
                    st.session_state.quiz_selected = None
                st.rerun()
