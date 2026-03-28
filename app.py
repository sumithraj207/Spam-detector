import streamlit as st
from model import (
    predict_message, get_accuracy, get_best_model_name,
    get_model_comparison, get_full_metrics,
    get_scam_words, get_message_stats,
    extract_text_from_image
)

st.set_page_config(
    page_title="SecureText — Spam Detector",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=Inter:wght@300;400;500;600&display=swap');

#MainMenu, footer, header { visibility: hidden; }
section.main > div { padding-top: 0rem; }
* { font-family: 'Inter', sans-serif; box-sizing: border-box; }

.stApp { background: #06090f; color: #e2e8f0; }

::-webkit-scrollbar { width: 4px; }
::-webkit-scrollbar-track { background: #0f172a; }
::-webkit-scrollbar-thumb { background: #334155; border-radius: 2px; }

/* HERO */
.hero { text-align: center; padding: 48px 40px 32px; max-width: 600px; margin: 0 auto; }
.hero-eyebrow { font-size: 10px; font-weight: 700; letter-spacing: 4px; color: #ef4444; text-transform: uppercase; margin-bottom: 14px; display: flex; align-items: center; justify-content: center; gap: 8px; }
.hero-eyebrow::before, .hero-eyebrow::after { content: ''; display: inline-block; width: 28px; height: 1px; background: #ef4444; opacity: 0.5; }
.hero-title { font-family: 'Syne', sans-serif; font-size: 52px; font-weight: 800; color: #f8fafc; margin: 0 0 14px; letter-spacing: -1px; line-height: 1; }
.hero-title span { color: #ef4444; }
.hero-sub { font-size: 15px; color: #475569; line-height: 1.7; margin: 0; }
.hero-pills { display: flex; justify-content: center; gap: 8px; flex-wrap: wrap; margin-top: 20px; }
.hero-pill { background: #0f172a; border: 1px solid #1e293b; border-radius: 100px; padding: 5px 14px; font-size: 11px; color: #64748b; }
.hero-pill span { color: #ef4444; font-weight: 600; }

.divider { border: none; border-top: 1px solid #0f172a; margin: 0 0 28px; }

.panel-label { font-size: 10px; font-weight: 700; letter-spacing: 3px; text-transform: uppercase; color: #334155; margin-bottom: 12px; }

/* TABS */
[data-baseweb="tab-list"] { background: #0d1117 !important; border-radius: 10px; padding: 4px; gap: 4px; border: 1px solid #1e293b; }
[data-baseweb="tab"] { border-radius: 8px !important; font-size: 13px !important; font-weight: 500 !important; color: #475569 !important; }
[aria-selected="true"] { background: #1e293b !important; color: #f1f5f9 !important; }

/* TEXTAREA */
textarea { background: #0d1117 !important; border: 1px solid #1e293b !important; border-radius: 12px !important; color: #cbd5e1 !important; font-size: 14px !important; line-height: 1.8 !important; resize: none !important; }
textarea:focus { border-color: #ef4444 !important; box-shadow: 0 0 0 3px rgba(239,68,68,0.07) !important; }

/* FILE UPLOADER */
[data-testid="stFileUploader"] { background: #0d1117; border: 2px dashed #1e293b; border-radius: 12px; padding: 6px; }
[data-testid="stFileUploader"]:hover { border-color: #ef4444; }

/* OCR PREVIEW */
.ocr-preview { background: #0a0e17; border: 1px solid #1e293b; border-radius: 10px; padding: 12px 14px; margin-top: 10px; font-size: 13px; color: #94a3b8; line-height: 1.7; max-height: 120px; overflow-y: auto; }
.ocr-label { font-size: 10px; font-weight: 700; letter-spacing: 2px; text-transform: uppercase; color: #334155; margin-bottom: 6px; }

/* SIGNAL STRIP */
.signal-strip { display: flex; gap: 8px; margin: 10px 0 0; flex-wrap: wrap; }
.signal { display: flex; align-items: center; gap: 5px; background: #0d1117; border: 1px solid #1e293b; border-radius: 8px; padding: 5px 10px; font-size: 12px; color: #64748b; }
.signal-dot { width: 6px; height: 6px; border-radius: 50%; flex-shrink: 0; }
.signal-dot-warn { background: #f59e0b; }
.signal-dot-ok   { background: #334155; }

/* BUTTON */
.stButton > button { background: #ef4444; color: white; border: none; border-radius: 10px; padding: 12px 28px; font-family: 'Syne', sans-serif; font-size: 14px; font-weight: 700; letter-spacing: 0.5px; transition: all 0.2s; }
.stButton > button:hover { background: #dc2626; transform: translateY(-1px); }

/* VERDICT CARDS */
.verdict-spam { background: linear-gradient(135deg, rgba(239,68,68,0.12), rgba(220,38,38,0.06)); border: 1px solid rgba(239,68,68,0.25); border-radius: 14px; padding: 20px 22px; }
.verdict-ham  { background: linear-gradient(135deg, rgba(34,197,94,0.10), rgba(22,163,74,0.04)); border: 1px solid rgba(34,197,94,0.22); border-radius: 14px; padding: 20px 22px; }
.verdict-icon { font-size: 28px; margin-bottom: 8px; }
.verdict-title-spam { font-family: 'Syne', sans-serif; font-size: 22px; font-weight: 800; color: #ef4444; margin: 0 0 4px; }
.verdict-title-ham  { font-family: 'Syne', sans-serif; font-size: 22px; font-weight: 800; color: #22c55e; margin: 0 0 4px; }
.verdict-sub { font-size: 13px; color: #64748b; margin: 0 0 16px; }

/* CONFIDENCE BAR */
.conf-row { margin-bottom: 12px; }
.conf-header { display: flex; justify-content: space-between; font-size: 12px; color: #64748b; margin-bottom: 6px; }
.conf-pct { font-weight: 600; color: #f1f5f9; }
.conf-track { background: #1e293b; border-radius: 6px; height: 7px; overflow: hidden; }
.conf-bar-spam { height: 7px; border-radius: 6px; background: linear-gradient(90deg, #b91c1c, #ef4444); }
.conf-bar-ham  { height: 7px; border-radius: 6px; background: linear-gradient(90deg, #15803d, #22c55e); }

/* CHIPS */
.chip-row { display: flex; flex-wrap: wrap; gap: 6px; margin-top: 8px; }
.chip-danger { background: rgba(239,68,68,0.1); color: #fca5a5; border: 1px solid rgba(239,68,68,0.2); padding: 3px 11px; border-radius: 100px; font-size: 11px; font-weight: 600; }
.chip-warn   { background: rgba(245,158,11,0.1); color: #fcd34d; border: 1px solid rgba(245,158,11,0.2); padding: 3px 11px; border-radius: 100px; font-size: 11px; font-weight: 600; }

/* INFO TABLE */
.info-table { margin-top: 14px; }
.info-row { display: flex; justify-content: space-between; align-items: center; padding: 9px 0; border-bottom: 1px solid #0f172a; font-size: 13px; }
.info-row:last-child { border-bottom: none; }
.info-key { color: #475569; }
.info-val { color: #cbd5e1; font-weight: 500; }
.info-val-warn { color: #f59e0b; font-weight: 600; }
.info-val-ok   { color: #22c55e; font-weight: 600; }

.section-title { font-size: 10px; font-weight: 700; letter-spacing: 2.5px; text-transform: uppercase; color: #334155; margin: 18px 0 10px; }

/* SAFETY TIPS */
.tip-box { background: #0a0e17; border: 1px solid #1e293b; border-left: 3px solid #ef4444; border-radius: 10px; padding: 14px 16px; margin-top: 14px; }
.tip-item { font-size: 12px; color: #64748b; padding: 3px 0; line-height: 1.6; }

/* EMPTY STATE */
.empty { display: flex; flex-direction: column; align-items: center; justify-content: center; padding: 60px 20px; text-align: center; }
.empty-icon { width: 48px; height: 48px; border-radius: 14px; background: #0d1117; border: 1px solid #1e293b; display: flex; align-items: center; justify-content: center; font-size: 22px; margin-bottom: 16px; }
.empty-title { font-family: 'Syne', sans-serif; font-size: 16px; font-weight: 700; color: #334155; margin-bottom: 6px; }
.empty-sub { font-size: 13px; color: #1e293b; line-height: 1.6; }

/* SIDEBAR */
[data-testid="stSidebar"] { background: #080b12 !important; border-right: 1px solid #0f172a; }
[data-testid="stSidebar"] * { color: #475569 !important; }
.sb-heading { font-family: 'Syne', sans-serif; font-size: 13px; font-weight: 700; color: #94a3b8 !important; letter-spacing: 0.5px; margin-bottom: 14px; }
.sb-label { font-size: 9px; font-weight: 700; letter-spacing: 2.5px; text-transform: uppercase; color: #1e293b !important; margin-bottom: 8px; }
.sb-stat { background: #0d1117; border: 1px solid #0f172a; border-radius: 10px; padding: 12px 14px; margin-bottom: 8px; }
.sb-stat-val { font-family: 'Syne', sans-serif; font-size: 20px; font-weight: 700; color: #22c55e !important; }
.sb-stat-key { font-size: 11px; color: #334155 !important; margin-top: 2px; }
.sb-model { background: #0d1117; border: 1px solid #0f172a; border-radius: 10px; padding: 11px 14px; margin-bottom: 6px; }
.sb-model-name { font-size: 12px; font-weight: 600; margin-bottom: 8px; }
.sb-model-best { color: #22c55e !important; }
.sb-model-other { color: #334155 !important; }
.sb-mrow { display: flex; justify-content: space-between; font-size: 11px; padding: 3px 0; border-bottom: 1px solid #0f172a; }
.sb-mrow:last-child { border-bottom: none; }
.sb-mkey { color: #334155 !important; }
.sb-mval { color: #475569 !important; font-weight: 600; }
.sb-mval-best { color: #22c55e !important; font-weight: 700; }

.footer { text-align: center; padding: 20px 0 12px; font-size: 11px; color: #1e293b; }
.footer span { color: #334155; }
</style>
""", unsafe_allow_html=True)

# ── SIDEBAR ──────────────────────────────────────────────────────────
with st.sidebar:
    best_name    = get_best_model_name()
    accuracy     = get_accuracy()
    full_metrics = get_full_metrics()

    st.markdown('<div class="sb-heading">Model Dashboard</div>', unsafe_allow_html=True)
    st.markdown(f"""
    <div class="sb-label">Active model</div>
    <div class="sb-stat">
        <div style="font-size:13px; font-weight:600; color:#94a3b8 !important;">{best_name}</div>
        <div class="sb-stat-key">Auto-selected by F1 score</div>
    </div>
    <div class="sb-stat">
        <div class="sb-stat-val">{accuracy}%</div>
        <div class="sb-stat-key">Accuracy on test set</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="sb-label" style="margin-top:14px;">Model comparison</div>', unsafe_allow_html=True)
    for name, m in full_metrics.items():
        is_best    = name == best_name
        name_class = "sb-model-best" if is_best else "sb-model-other"
        tag        = " ★" if is_best else ""
        val_class  = "sb-mval-best" if is_best else "sb-mval"
        st.markdown(f"""
        <div class="sb-model">
            <div class="sb-model-name {name_class}">{name}{tag}</div>
            <div class="sb-mrow"><span class="sb-mkey">Accuracy</span><span class="{val_class}">{m['accuracy']}%</span></div>
            <div class="sb-mrow"><span class="sb-mkey">Precision</span><span class="{val_class}">{m['precision']}%</span></div>
            <div class="sb-mrow"><span class="sb-mkey">Recall</span><span class="{val_class}">{m['recall']}%</span></div>
            <div class="sb-mrow"><span class="sb-mkey">F1 Score</span><span class="{val_class}">{m['f1']}%</span></div>
        </div>
        """, unsafe_allow_html=True)

# ── HERO ─────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <div class="hero-eyebrow">AI Spam Detection</div>
    <h1 class="hero-title">Secure<span>Text</span></h1>
    <p class="hero-sub">Paste a message or upload a screenshot — instantly detect spam, scams, and phishing using ML</p>
    <div class="hero-pills">
        <div class="hero-pill"><span>TF-IDF</span> + Bigrams</div>
        <div class="hero-pill"><span>3</span> Models</div>
        <div class="hero-pill"><span>OCR</span> Screenshot Support</div>
        <div class="hero-pill"><span>44</span> Risk Keywords</div>
    </div>
</div>
<hr class="divider">
""", unsafe_allow_html=True)

# ── LAYOUT ───────────────────────────────────────────────────────────
left, right = st.columns([1, 1.05], gap="large")

# ── LEFT — INPUT ─────────────────────────────────────────────────────
with left:
    st.markdown('<div class="panel-label">Message Input</div>', unsafe_allow_html=True)

    tab_text, tab_image = st.tabs(["  Paste Text  ", "  Upload Screenshot  "])

    user_input = ""

    with tab_text:
        typed = st.text_area(
            "msg",
            height=180,
            placeholder="Paste the message you want to scan...\n\nTry: Congratulations! You've won ₹50,000. Click here to claim now!",
            label_visibility="collapsed"
        )
        if typed.strip():
            user_input = typed

    with tab_image:
        st.markdown("<br>", unsafe_allow_html=True)
        uploaded_img = st.file_uploader(
            "Upload screenshot",
            type=["png", "jpg", "jpeg", "webp"],
            label_visibility="collapsed"
        )
        if uploaded_img:
            st.image(uploaded_img, caption="Uploaded screenshot", use_container_width=True)
            with st.spinner("Extracting text from image..."):
                extracted = extract_text_from_image(uploaded_img)

            if extracted == "OCR_NOT_INSTALLED":
                st.error("easyocr not installed. Run: pip install easyocr pillow")
            elif extracted:
                user_input = extracted
                st.markdown('<div class="ocr-label">Extracted text</div>', unsafe_allow_html=True)
                st.markdown(f'<div class="ocr-preview">{extracted}</div>', unsafe_allow_html=True)
                st.success(f"Extracted {len(extracted.split())} words from screenshot")
            else:
                st.error("Could not extract text. Try a clearer screenshot with readable text.")

    # Live signal strip
    if user_input.strip():
        stats = get_message_stats(user_input)
        flags = []
        if stats['has_url']:              flags.append(("Contains URL", "warn"))
        if stats['caps_ratio'] > 25:      flags.append((f"High caps ({stats['caps_ratio']}%)", "warn"))
        if stats['exclamations'] > 1:     flags.append((f"{stats['exclamations']} exclamations", "warn"))
        if stats['has_numbers']:          flags.append(("Contains numbers", "ok"))

        signals_html = ""
        for label, kind in flags:
            dot = "signal-dot-warn" if kind == "warn" else "signal-dot-ok"
            signals_html += f'<div class="signal"><div class="signal-dot {dot}"></div>{label}</div>'
        signals_html += f'<div class="signal"><div class="signal-dot signal-dot-ok"></div>{stats["word_count"]} words</div>'
        st.markdown(f'<div class="signal-strip">{signals_html}</div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    _, btn_col, _ = st.columns([1.5, 2, 1.5])
    with btn_col:
        analyze = st.button("Analyze →", use_container_width=True)

# ── RIGHT — RESULTS ──────────────────────────────────────────────────
with right:
    st.markdown('<div class="panel-label">Analysis Results</div>', unsafe_allow_html=True)

    if not analyze:
        st.markdown("""
        <div class="empty">
            <div class="empty-icon">🛡️</div>
            <div class="empty-title">Ready to scan</div>
            <div class="empty-sub">Paste a message or upload a screenshot,<br>then click Analyze</div>
        </div>
        """, unsafe_allow_html=True)

    elif not user_input.strip():
        st.warning("Please paste a message or upload a screenshot first.")

    else:
        prediction, probability = predict_message(user_input)
        scam_words = get_scam_words(user_input)
        stats      = get_message_stats(user_input)

        spam_conf = round(probability[1] * 100, 1)
        ham_conf  = round(probability[0] * 100, 1)

        if prediction == 1:
            st.markdown(f"""
            <div class="verdict-spam">
                <div class="verdict-icon">⚠️</div>
                <div class="verdict-title-spam">Spam Detected</div>
                <div class="verdict-sub">This message shows strong spam or phishing characteristics</div>
                <div class="conf-row">
                    <div class="conf-header"><span>Spam confidence</span><span class="conf-pct">{spam_conf}%</span></div>
                    <div class="conf-track"><div class="conf-bar-spam" style="width:{spam_conf}%;"></div></div>
                </div>
                <div class="conf-row">
                    <div class="conf-header"><span>Safe confidence</span><span class="conf-pct">{ham_conf}%</span></div>
                    <div class="conf-track"><div class="conf-bar-ham" style="width:{ham_conf}%;"></div></div>
                </div>
            </div>
            """, unsafe_allow_html=True)

            if scam_words:
                st.markdown('<div class="section-title">Risk keywords detected</div>', unsafe_allow_html=True)
                chips = "".join(f'<span class="chip-danger">{w}</span>' for w in scam_words)
                st.markdown(f'<div class="chip-row">{chips}</div>', unsafe_allow_html=True)

            st.markdown("""
            <div class="tip-box">
                <div class="tip-item">Do not click any links in this message</div>
                <div class="tip-item">Never share OTPs, passwords, or bank details</div>
                <div class="tip-item">Report to cybercrime.gov.in or call 1930</div>
            </div>
            """, unsafe_allow_html=True)

        else:
            st.markdown(f"""
            <div class="verdict-ham">
                <div class="verdict-icon">✅</div>
                <div class="verdict-title-ham">Message Looks Safe</div>
                <div class="verdict-sub">No significant spam patterns detected</div>
                <div class="conf-row">
                    <div class="conf-header"><span>Safe confidence</span><span class="conf-pct">{ham_conf}%</span></div>
                    <div class="conf-track"><div class="conf-bar-ham" style="width:{ham_conf}%;"></div></div>
                </div>
                <div class="conf-row">
                    <div class="conf-header"><span>Spam confidence</span><span class="conf-pct">{spam_conf}%</span></div>
                    <div class="conf-track"><div class="conf-bar-spam" style="width:{spam_conf}%;"></div></div>
                </div>
            </div>
            """, unsafe_allow_html=True)

            if scam_words:
                st.markdown('<div class="section-title">Words noted</div>', unsafe_allow_html=True)
                chips = "".join(f'<span class="chip-warn">{w}</span>' for w in scam_words)
                st.markdown(f'<div class="chip-row">{chips}</div>', unsafe_allow_html=True)
                st.markdown('<div style="font-size:12px;color:#475569;margin-top:6px;">Flagged words present but overall pattern appears legitimate.</div>', unsafe_allow_html=True)

        # Message signals
        url_val  = "<span class='info-val-warn'>Yes</span>" if stats['has_url']          else "<span class='info-val-ok'>No</span>"
        caps_val = f"<span class='info-val-warn'>{stats['caps_ratio']}%</span>" if stats['caps_ratio'] > 25 else f"<span class='info-val-ok'>{stats['caps_ratio']}%</span>"
        excl_val = f"<span class='info-val-warn'>{stats['exclamations']}</span>" if stats['exclamations'] > 1 else f"<span class='info-val-ok'>{stats['exclamations']}</span>"
        risk_val = f"<span class='info-val-warn'>{len(scam_words)}</span>" if scam_words else "<span class='info-val-ok'>0</span>"

        st.markdown(f"""
        <div class="section-title">Message signals</div>
        <div class="info-table">
            <div class="info-row"><span class="info-key">Word count</span><span class="info-val">{stats['word_count']}</span></div>
            <div class="info-row"><span class="info-key">Contains URL</span>{url_val}</div>
            <div class="info-row"><span class="info-key">Caps ratio</span>{caps_val}</div>
            <div class="info-row"><span class="info-key">Exclamation marks</span>{excl_val}</div>
            <div class="info-row"><span class="info-key">Risk keywords</span>{risk_val}</div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown('<div class="section-title" style="margin-top:16px;">Confidence breakdown</div>', unsafe_allow_html=True)
        c1, c2 = st.columns(2)
        c1.metric("Spam score", f"{spam_conf}%")
        c2.metric("Safe score", f"{ham_conf}%")

# ── FOOTER ────────────────────────────────────────────────────────────
st.markdown("""
<hr style="border:none;border-top:1px solid #0f172a;margin:32px 0 0;">
<div class="footer">
    SecureText © 2026 — <span>Python · Scikit-learn · TF-IDF · Tesseract OCR · Streamlit</span>
</div>
""", unsafe_allow_html=True)