# 🎰 Casino Academy — Streamlit

App interattiva per imparare le strategie di Blackjack e Poker Texas Hold'em.

## Funzionalità

- **Blackjack** — lezioni, tabella strategia di base, simulatore con chip virtuali e suggerimenti in tempo reale
- **Poker** — lezioni, ranking delle mani, guida alle posizioni al tavolo
- **Quiz** — domande su strategia con spiegazioni dettagliate
- **Sistema XP/Livelli** — progressi salvati per sessione

## Come usare

### Locale

```bash
pip install -r requirements.txt
streamlit run app.py
```

### Deploy su Streamlit Cloud (gratis)

1. Carica questa cartella su GitHub
2. Vai su [share.streamlit.io](https://share.streamlit.io)
3. Connetti il repo e seleziona `app.py`
4. Clicca **Deploy** — in 2 minuti è online!

## Struttura

```
casino_app/
├── app.py           # App principale
├── blackjack.py     # Logica di gioco
├── data.py          # Lezioni, quiz, dati
├── styles.py        # CSS custom
└── requirements.txt
```
