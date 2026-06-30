import streamlit as st
import pandas as pd

st.set_page_config(page_title="GymCount", page_icon="☄️", layout="centered")

# ---------- STYLE ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Archivo+Black&family=Inter:wght@400;600;800&display=swap');

.stApp {
    background: linear-gradient(135deg, #0E1F17 0%, #16291C 100%);
}

* { font-family: 'Inter', sans-serif; }

.hero-title {
    font-family: 'Archivo Black', sans-serif;
    font-size: clamp(32px, 9vw, 56px);
    color: #FF8200;
    line-height: 1;
    margin-bottom: 0;
    letter-spacing: -1px;
    white-space: nowrap;
}

.hero-sub {
    font-family: 'Inter', sans-serif;
    font-weight: 600;
    color: #4CAF6D;
    font-size: 16px;
    letter-spacing: 3px;
    text-transform: uppercase;
    margin-top: 4px;
}

.status-card {
    background: #16291C;
    border: 2px solid #2A4533;
    border-radius: 16px;
    padding: 28px;
    text-align: center;
}

.big-number {
    font-family: 'Archivo Black', sans-serif;
    font-size: 64px;
    color: white;
    line-height: 1;
}

.status-pill {
    display: inline-block;
    padding: 8px 20px;
    border-radius: 999px;
    font-weight: 800;
    font-size: 14px;
    letter-spacing: 1px;
    text-transform: uppercase;
    margin-top: 12px;
}

.pill-moderate { background: #FF8200; color: #16291C; }
.pill-low { background: #4CAF6D; color: #0E1F17; }
.pill-high { background: #E53935; color: white; }

.section-label {
    font-family: 'Archivo Black', sans-serif;
    color: white;
    font-size: 22px;
    border-left: 6px solid #FF8200;
    padding-left: 14px;
    margin-top: 36px;
    margin-bottom: 16px;
}

.tip-row {
    background: #16291C;
    border-radius: 12px;
    padding: 16px 20px;
    margin-bottom: 10px;
    color: white;
    font-weight: 600;
    border-left: 4px solid #4CAF6D;
}

.tip-row.warn { border-left: 4px solid #E53935; }
.tip-row.now { border-left: 4px solid #FF8200; }

.footer-tag {
    color: #4CAF6D;
    font-size: 13px;
    text-align: center;
    margin-top: 40px;
    letter-spacing: 1px;
}
</style>
""", unsafe_allow_html=True)

# ---------- HERO ----------
st.markdown('<div class="hero-title">☄️GYMCOUNT</div>', unsafe_allow_html=True)
st.markdown('<div class="hero-sub">UREC LIVE OCCUPANCY · UT DALLAS</div>', unsafe_allow_html=True)
st.write("")

# ---------- TABS ----------
gym_tab, court_tab = st.tabs(["🏋️ GYM", "🏀 COURT"])

# ============================================================
# GYM TAB
# ============================================================
with gym_tab:
    st.markdown('<div class="section-label">⏱️ CHECK A DIFFERENT TIME</div>', unsafe_allow_html=True)
    selected_hour = st.select_slider(
        "Drag to see occupancy at different times today",
        options=["8am","9am","10am","11am","12pm","1pm","2pm","3pm","4pm","5pm","6pm","7pm","8pm"],
        value="12pm"
    )

    hourly_counts = {
        "8am": 20, "9am": 30, "10am": 40, "11am": 55, "12pm": 60,
        "1pm": 50, "2pm": 45, "3pm": 50, "4pm": 65, "5pm": 85,
        "6pm": 90, "7pm": 70, "8pm": 40
    }

    current_count = hourly_counts[selected_hour]
    max_capacity = 100
    percentage = current_count / max_capacity

    if percentage < 0.4:
        pill_class, label = "pill-low", "🟢 NOT BUSY"
    elif percentage < 0.7:
        pill_class, label = "pill-moderate", "🟡 MODERATE"
    else:
        pill_class, label = "pill-high", "🔴 BUSY"

    st.markdown(f"""
    <div class="status-card">
        <div style="color:#4CAF6D;font-weight:700;letter-spacing:2px;font-size:13px;margin-bottom:8px;">AT {selected_hour.upper()}</div>
        <div class="big-number">{current_count}<span style="font-size:28px;color:#4CAF6D;"> / {max_capacity}</span></div>
        <div class="status-pill {pill_class}">{label}</div>
    </div>
    """, unsafe_allow_html=True)

    st.progress(percentage)

    notify_me = st.checkbox("🔔 Notify me when it's not busy")
    if notify_me:
        st.toast("You'll get notified when occupancy drops below 40%!", icon="🔔")

    # ---------- CHART ----------
    st.markdown('<div class="section-label">TYPICAL BUSY HOURS TODAY</div>', unsafe_allow_html=True)

    data = pd.DataFrame({
        "Hour": ["8am","9am","10am","11am","12pm","1pm","2pm","3pm","4pm","5pm","6pm","7pm","8pm"],
        "People": [20, 30, 40, 55, 60, 50, 45, 50, 65, 85, 90, 70, 40]
    })
    st.bar_chart(data.set_index("Hour")["People"], color="#FF8200")

    # ---------- AI RECOMMENDATIONS ----------
    st.markdown('<div class="section-label">🤖 BEST TIMES TO GO TODAY</div>', unsafe_allow_html=True)

    st.markdown('<div class="tip-row now">✅ Right now is a good time: moderate crowd</div>', unsafe_allow_html=True)
    st.markdown('<div class="tip-row">💡 Least busy: 8am – 10am and after 8pm</div>', unsafe_allow_html=True)
    st.markdown('<div class="tip-row warn">⚠️ Avoid 5pm – 7pm: typically peak hours</div>', unsafe_allow_html=True)

# ============================================================
# COURT TAB
# ============================================================
with court_tab:
    st.markdown('<div class="section-label">🏀 SELECT A COURT</div>', unsafe_allow_html=True)
    st.write("Tap a court below to see live availability and join the queue.")

    court_data = {
        "Court 1": {"status": "🔴 In Use", "players": "4v4 Full Court", "queue": 2, "wait": "~15 min"},
        "Court 2": {"status": "🟡 Half Court", "players": "2v2 Pickup", "queue": 0, "wait": "Open now"},
        "Court 3": {"status": "🟢 Open", "players": "No one playing", "queue": 0, "wait": "Open now"},
    }
    cols = st.columns(3)
    if "selected_court" not in st.session_state:
        st.session_state.selected_court = None

    for i, court_name in enumerate(court_data.keys()):
        with cols[i]:
            if st.button(court_name, use_container_width=True):
                st.session_state.selected_court = court_name

    if st.session_state.selected_court:
        court = court_data[st.session_state.selected_court]
        st.markdown(f"""
        <div class="status-card" style="margin-top:20px;">
            <div style="color:#4CAF6D;font-weight:700;letter-spacing:2px;font-size:13px;margin-bottom:8px;">{st.session_state.selected_court.upper()}</div>
            <div style="font-size:32px;font-weight:800;color:white;margin-bottom:6px;">{court['status']}</div>
            <div style="color:#A0B5A6;font-size:14px;">{court['players']}</div>
        </div>
        """, unsafe_allow_html=True)

        col1, col2 = st.columns(2)
        with col1:
            st.metric("Players in Queue", court["queue"])
        with col2:
            st.metric("Estimated Wait", court["wait"])

        st.write("")
        if st.button(f"➕ Join Queue for {st.session_state.selected_court}", use_container_width=True):
            st.success(f"You're in! You're #{court['queue'] + 1} in line for {st.session_state.selected_court}. We'll notify you when it's your turn.")
    else:
        st.info("👆 Select a court above to see its current status")

# ---------- FOOTER ----------
st.markdown('<div class="footer-tag">DATA UPDATED HOURLY · GYMCOUNT BETA · UTD UREC PILOT</div>', unsafe_allow_html=True)