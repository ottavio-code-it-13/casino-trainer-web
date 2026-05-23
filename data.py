BJ_LESSONS = [
    {
        "title": "Come si gioca",
        "icon": "🎯",
        "content": "L'obiettivo è avvicinarsi a 21 senza sballare, e battere il punteggio del banco. Il banco deve pescare fino a 17. Figura e 10 valgono 10, l'Asso vale 1 o 11.",
        "tip": "Non devi fare 21, devi battere il banco. A volte 15 basta se il banco sballa!"
    },
    {
        "title": "Il vantaggio della casa",
        "icon": "📊",
        "content": "Con la strategia di base corretta, il vantaggio della casa scende allo 0.5%. Questo è il miglior margine tra tutti i giochi da casinò. Senza strategia, il vantaggio sale al 2-4%.",
        "tip": "Ogni decisione sbagliata regala soldi al casinò. Vale la pena imparare bene!"
    },
    {
        "title": "Quando pescare",
        "icon": "🃏",
        "content": "Pesca se hai 8 o meno (sempre). Pesca 12-16 se il banco ha 7 o più. Stai su 17+ sempre. La carta scoperta del banco è la tua bussola: se è bassa (2-6), lascia che sia lui a sballare.",
        "tip": "Il banco DEVE pescare con 16 o meno. Con carta scoperta 2-6, il banco sballa spesso!"
    },
    {
        "title": "Raddoppiare (Double Down)",
        "icon": "💰",
        "content": "Raddoppi la puntata e ricevi esattamente una carta. Fallo con 11 quasi sempre, con 10 contro banco debole, con 9 contro banco molto debole (3-6). È uno dei momenti più profittevoli.",
        "tip": "Molti giocatori hanno paura di raddoppiare. Ma matematicamente è spesso la mossa giusta!"
    },
    {
        "title": "Dividere (Split)",
        "icon": "✂️",
        "content": "Dividi sempre Assi e 8. Non dividere mai 10, J, Q, K (hai già 20!). Non dividere 5 (usa il doppio invece). Dividi 9 contro banco 2-9 eccetto 7.",
        "tip": "Due mani da 8 sono meglio di una mano da 16, che è la peggiore possibile."
    },
]

POKER_LESSONS = [
    {
        "title": "Le regole base",
        "icon": "📖",
        "content": "Nel Texas Hold'em ricevi 2 carte private (hole cards) e ci sono 5 carte comunitarie. Vinci con la migliore combinazione di 5 carte tra le 7 disponibili.",
        "tip": "Le fasi sono: Pre-flop → Flop (3 carte) → Turn (1 carta) → River (1 carta) → Showdown."
    },
    {
        "title": "Starting hands",
        "icon": "🤲",
        "content": "Le mani premium sono AA, KK, QQ, JJ, AK (suited). Mani forti: TT, 99, AQ, AJ suited. Il 70% dei giocatori perde perché gioca troppi mani. Essere selettivi è la prima regola.",
        "tip": "Fold early, fold often. Folding è una mossa strategica, non una sconfitta!"
    },
    {
        "title": "La posizione",
        "icon": "📍",
        "content": "Agire per ultimo è un enorme vantaggio. Vedi come puntano tutti gli altri prima di decidere. Dal Button puoi giocare molte più mani rispetto all'early position.",
        "tip": "Position is power. Una mano mediocre dal Button vale più di una buona mano dall'early position."
    },
    {
        "title": "Il pot odds",
        "icon": "🧮",
        "content": "Pot odds = quanto costa chiamare vs quanto c'è nel pot. Se il pot è 100 e devi chiamare 20, hai 5:1. Se la probabilità di vincere è >16%, conviene chiamare. Impara i draw più comuni.",
        "tip": "Flush draw = ~35% (9 outs). Straight draw = ~31% (8 outs). Open-ended straight = più outs!"
    },
    {
        "title": "Il bluff",
        "icon": "🎭",
        "content": "Un bluff credibile racconta una storia coerente. Bluffa solo quando hai una ragione (semi-bluff con draw, steal in late position, squeeze). Non bluffare mai più avversari contemporaneamente.",
        "tip": "Il semi-bluff (bluff con possibilità di migliorare) è il bluff più potente per principianti."
    },
]

POKER_HANDS = [
    {"name": "Royal Flush", "emoji": "👑", "desc": "A-K-Q-J-10 dello stesso seme. La mano più forte in assoluto."},
    {"name": "Scala Reale", "emoji": "🔥", "desc": "5 carte in sequenza dello stesso seme (es. 7-8-9-10-J di ♠)."},
    {"name": "Poker", "emoji": "⚡", "desc": "4 carte dello stesso valore (es. quattro Re)."},
    {"name": "Full House", "emoji": "🏠", "desc": "3 carte uguali + una coppia (es. K-K-K-5-5)."},
    {"name": "Colore", "emoji": "🌊", "desc": "5 carte dello stesso seme, non in sequenza."},
    {"name": "Scala", "emoji": "📈", "desc": "5 carte in sequenza di semi diversi (es. 4-5-6-7-8)."},
    {"name": "Tris", "emoji": "3️⃣", "desc": "3 carte dello stesso valore."},
    {"name": "Doppia Coppia", "emoji": "✌️", "desc": "Due coppie diverse (es. J-J e 7-7)."},
    {"name": "Coppia", "emoji": "2️⃣", "desc": "2 carte dello stesso valore."},
    {"name": "Carta Alta", "emoji": "🃏", "desc": "Nessuna combinazione: vince la carta più alta."},
]

POKER_POSITIONS = [
    {"name": "Early Position", "short": "EP", "desc": "Agisci tra i primi. Gioca solo mani premium: AA, KK, QQ, JJ, AK, AQ suited. Sei in svantaggio perché gli altri vedono le tue azioni."},
    {"name": "Middle Position", "short": "MP", "desc": "Posizione intermedia. Puoi aggiungere: TT, 99, AJ, KQ. Hai informazioni parziali."},
    {"name": "Late Position / Button", "short": "BTN", "desc": "La posizione più forte! Agisci per ultimo. Puoi giocare più mani: 88-22, suited connectors, AX suited. Hai massima informazione."},
    {"name": "Blinds", "short": "BB/SB", "desc": "Hai già investito. In SB sei fuori posizione per tutto il hand. In BB puoi difendere più largamente contro steal."},
]

QUIZ = [
    {"q": "Hai 11, il banco mostra 6. Cosa fai?", "opts": ["Pesca", "Stai", "Raddoppia", "Dividi"], "correct": 2, "exp": "11 vs 6 del banco (debolissimo): raddoppiare è la mossa ottimale matematicamente."},
    {"q": "Hai due 8 (totale 16). Cosa fai?", "opts": ["Stai", "Pesca", "Raddoppia", "Dividi"], "correct": 3, "exp": "8+8 si divide SEMPRE. 16 è la mano peggiore, due mani da 8 sono molto meglio."},
    {"q": "Hai 15, il banco mostra 10. Cosa fai?", "opts": ["Stai", "Pesca", "Raddoppia", "Dividi"], "correct": 1, "exp": "Banco con 10 è forte: peschi sperando di migliorare. Stare con 15 contro 10 perde spesso."},
    {"q": "Hai due 10 (totale 20). Cosa fai?", "opts": ["Stai", "Pesca", "Raddoppia", "Dividi"], "correct": 0, "exp": "20 è fantastico! Non dividere MAI i 10. Stai e goditi la mano forte."},
    {"q": "Nel poker, qual è la mano più forte?", "opts": ["Poker (4 uguali)", "Full House", "Royal Flush", "Scala Reale"], "correct": 2, "exp": "Royal Flush (A-K-Q-J-10 stesso seme) è la mano imbattibile."},
    {"q": "Sei in early position. Quale mano giochi?", "opts": ["7-2 offsuit", "J-9 suited", "AA", "5-6 suited"], "correct": 2, "exp": "In EP giochi solo mani premium come AA. Le altre mani sono troppo rischiose in svantaggio di posizione."},
    {"q": "Cos'è un semi-bluff?", "opts": ["Bluffare senza carte", "Bluffare con un draw che può migliorare", "Bluffare sempre", "Chiamare con mano debole"], "correct": 1, "exp": "Il semi-bluff è potente: se vieni chiamato, hai ancora possibilità di vincere migliorando la mano."},
    {"q": "Il pot è 100€, devi chiamare 25€. Qual è il tuo pot odds?", "opts": ["2:1", "3:1", "4:1", "5:1"], "correct": 2, "exp": "100÷25=4. Hai odds 4:1, quindi servono >20% di probabilità di vincere per chiamare."},
]
