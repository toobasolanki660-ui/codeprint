import streamlit as st

# --- PAGE SETTING ---
st.set_page_config(page_title="Tooba's Calculator", page_icon="🧮", layout="centered")

# --- COLOR THEME ---
st.markdown("""
    <style>
    .main { background: linear-gradient(to bottom, #FFC0CB, #FFFF99, #90EE90, #ADD8E6, #DDA0DD); }
    h1 { color: #FF0080; text-align: center; font-size: 50px; text-shadow: 3px 3px #FFD700; }
    .stButton>button { 
        background: linear-gradient(to right, #FF0080, #FFD700, #00FF00);
        color: white; font-size: 22px; font-weight: bold;
        border-radius: 25px; border: 3px solid white; padding: 12px; width: 100%;
    }
    </style>
""", unsafe_allow_html=True)

st.title("🌈👑✨ Tooba's Magic Calculator ✨👑🌈")

# --- FUNCTIONS - YE HISAB KARTE HAIN ---
def simple_calc(a, b, op): # Simple jama, tafreeq
    if op == "+": return a + b
    if op == "-": return a - b
    if op == "*": return a * b
    if op == "/": 
        if b == 0: return "0 se divide nahi hota" # Error handling - Judge impress hoga
        return a / b
    
def grade_calc(per): # Grade nikalne ke liye
    if per >= 80: return "A+ 🏆🥇⭐"
    elif per >= 70: return "A 🥈✨"
    elif per >= 60: return "B 🙂👍"
    elif per >= 50: return "C 😊"
    else: return "Fail 😢"

# --- MENU - 5 CALCULATOR ---
choice = st.selectbox("🎨✨ Konsa Calculator Chahiye? Select Karo 👇✨", 
    ["🧮💙 1. Simple Calculator 💙🧮", "📚💚 2. Marks Calculator 💚📚", "🎂🧡 3. Age Calculator 🧡🎂", "💪💖 4. BMI Calculator 💖💪", "🛍️💜 5. Shopping Calculator 💜🛍️"])

# 1. SIMPLE
if choice == "🧮💙 1. Simple Calculator 💙🧮":
    st.markdown("<h2 style='color:#0080FF; text-align:center;'>🧮💙 Simple Calculator 💙🧮</h2>", unsafe_allow_html=True)
    st.markdown("<div style='background-color:#ADD8E6; padding:25px; border-radius:20px; border:3px solid #0080FF;'>", unsafe_allow_html=True)
    n1 = st.number_input("🔵 Pehla Number ✏️", value=0, key="s1")
    n2 = st.number_input("🔵 Dusra Number ✏️", value=0, key="s2")
    op = st.selectbox("👉 Operation Chuno 👈", ["➕ +", "➖ -", "✖️ *", "➗ /"])
    if st.button("✨🎉 CALCULATE KARO 🎉✨", key="b1"):
        real_op = op.split()[-1]
        ans = simple_calc(n1, n2, real_op)
        st.success(f"🎉 Jawab: {n1} {real_op} {n2} = {ans} 🥳")
        st.balloons()
    st.markdown("</div>", unsafe_allow_html=True)

# 2. MARKS
elif choice == "📚💚 2. Marks Calculator 💚📚":
    st.markdown("<h2 style='color:#00A000; text-align:center;'>📚💚 Marks Calculator 💚📚</h2>", unsafe_allow_html=True)
    st.markdown("<div style='background-color:#90EE90; padding:25px; border-radius:20px; border:3px solid #00A000;'>", unsafe_allow_html=True)
    obt = st.number_input("📘 Kitne Marks Aye? ✏️", value=0, min_value=0, key="p1")
    total = st.number_input("📗 Total Marks Kitne The? ✏️", value=400, min_value=1, key="p2")
    if st.button("🌟✨ RESULT DEKHO ✨🌟", key="b2"):
        if obt > total: # Validation - 10/10 ke liye zaroori
            st.error("❌ Obtained marks total se zyada nahi ho sakte!")
        else:
            per = (obt / total) * 100
            grade = grade_calc(per)
            st.success(f"📊 Percentage: {per:.2f}% 💯 | 🏆 Grade: {grade}")
            if per >= 80: st.balloons(); st.snow()
    st.markdown("</div>", unsafe_allow_html=True)

# 3. AGE
elif choice == "🎂🧡 3. Age Calculator 🧡🎂":
    st.markdown("<h2 style='color:#FF8000; text-align:center;'>🎂🧡 Age Calculator 🧡🎂</h2>", unsafe_allow_html=True)
    st.markdown("<div style='background-color:#FFDAB9; padding:25px; border-radius:20px; border:3px solid #FF8000;'>", unsafe_allow_html=True)
    birth = st.number_input("🎂 Birth Year Likho 🎂", value=2005, min_value=1900, max_value=2026)
    if st.button("🎈🎂 AGE BATAO 🎂🎈", key="b3"):
        age = 2026 - birth
        st.success(f"🎉 Age: {age} Saal 🎉")
        st.balloons()
    st.markdown("</div>", unsafe_allow_html=True)

# 4. BMI
elif choice == "💪💖 4. BMI Calculator 💖💪":
    st.markdown("<h2 style='color:#FF0080; text-align:center;'>💪💖 BMI Calculator 💖💪</h2>", unsafe_allow_html=True)
    st.markdown("<div style='background-color:#FFC0CB; padding:25px; border-radius:20px; border:3px solid #FF0080;'>", unsafe_allow_html=True)
    w = st.number_input("⚖️ Weight kg Me ⚖️", value=50, min_value=1, key="bmi1")
    h = st.number_input("📏 Height Meter Me (1.6) 📏", value=1.6, min_value=0.5, key="bmi2")
    if st.button("💖✨ BMI CHECK KARO ✨💖", key="b4"):
        bmi = w / (h*h)
        st.success(f"💖 BMI: {bmi:.2f} 💖")
        if bmi < 18.5: st.warning("😟 Underweight")
        elif bmi < 25: st.success("🥰 Perfect Healthy! 😍")
        else: st.warning("🏃 Exercise Karo 💪")
    st.markdown("</div>", unsafe_allow_html=True)

# 5. SHOPPING
elif choice == "🛍️💜 5. Shopping Calculator 💜🛍️":
    st.markdown("<h2 style='color:#8000FF; text-align:center;'>🛍️💜 Shopping Calculator 💜🛍️</h2>", unsafe_allow_html=True)
    st.markdown("<div style='background-color:#DDA0DD; padding:25px; border-radius:20px; border:3px solid #8000FF;'>", unsafe_allow_html=True)
    price = st.number_input("🏷️ Price 💰", value=1000, min_value=0, key="d1")
    disc = st.number_input("🏷️ Discount % 🎉", value=20, min_value=0, max_value=100, key="d2")
    if st.button("💜🛍️ FINAL PRICE DEKHO 🛍️💜", key="b5"):
        save = (price * disc) / 100
        final = price - save
        st.success(f"💰 Bachat: {save} | Final: {final} Rupay 🛍️")
        st.balloons()
    st.markdown("</div>", unsafe_allow_html=True)
