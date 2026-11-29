import streamlit as st

# 🌈 SUPER COLORFUL + EMOJI THEME 🌈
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
st.markdown("<h2 style='text-align:center; color:#FF0080;'>💖⭐ Made With Love By Tooba ⭐💖</h2>", unsafe_allow_html=True)
st.markdown("<h3 style='text-align:center;'>🎉🎨 5 Calculator In 1 - Sab Se Best 🎨🎉</h3>", unsafe_allow_html=True)

def simple_calc(a, b, op):
    if op == "+": return a + b
    if op == "-": return a - b
    if op == "*": return a * b
    if op == "/": return a / b if b != 0 else "Error 😅"
    
def grade_calc(per):
    if per >= 80: return "A+ 🏆🥇⭐"
    elif per >= 70: return "A 🥈✨"
    elif per >= 60: return "B 🙂👍"
    elif per >= 50: return "C 😊"
    else: return "Fail 😢 Try Again 💪"

choice = st.selectbox("🎨✨ Konsa Magic Chahiye? Select Karo 👇✨", 
    ["🧮💙 1. Simple Calculator 💙🧮", "📚💚 2. Marks Calculator 💚📚", "🎂🧡 3. Age Calculator 🧡🎂", "💪💖 4. BMI Calculator 💖💪", "🛍️💜 5. Shopping Calculator 💜🛍️"])

# 1. SIMPLE - BLUE 💙
if choice == "🧮💙 1. Simple Calculator 💙🧮":
    st.markdown("<h2 style='color:#0080FF; text-align:center;'>🧮💙 Simple Calculator 💙🧮</h2>", unsafe_allow_html=True)
    st.markdown("<div style='background-color:#ADD8E6; padding:25px; border-radius:20px; border:3px solid #0080FF;'>", unsafe_allow_html=True)
    st.write("🔢➕➖✖️➗ Numbers Dalo, Jawab Pao! 🎯")
    n1 = st.number_input("🔵 Pehla Number ✏️", value=0, key="s1")
    n2 = st.number_input("🔵 Dusra Number ✏️", value=0, key="s2")
    op = st.selectbox("👉 Operation Chuno 👈", ["➕ +", "➖ -", "✖️ *", "➗ /"])
    if st.button("✨🎉 CALCULATE KARO 🎉✨", key="b1"):
        real_op = op.split()[-1]
        ans = simple_calc(n1, n2, real_op)
        st.success(f"🎉🥳 Jawab: {n1} {real_op} {n2} = {ans} 🥳🎉")
        st.balloons()
    st.markdown("</div>", unsafe_allow_html=True)

# 2. MARKS - GREEN 💚
elif choice == "📚💚 2. Marks Calculator 💚📚":
    st.markdown("<h2 style='color:#00A000; text-align:center;'>📚💚 Marks Calculator 💚📚</h2>", unsafe_allow_html=True)
    st.markdown("<div style='background-color:#90EE90; padding:25px; border-radius:20px; border:3px solid #00A000;'>", unsafe_allow_html=True)
    st.write("📝✏️ Apne Marks Likho, Grade Dekho! 🏆")
    obt = st.number_input("📘 Kitne Marks Aye? ✏️", value=0, key="p1")
    total = st.number_input("📗 Total Marks Kitne The? ✏️", value=400, key="p2")
    if st.button("🌟✨ RESULT DEKHO ✨🌟", key="b2"):
        per = (obt / total) * 100
        grade = grade_calc(per)
        st.success(f"📊 Percentage: {per:.2f}% 💯")
        st.success(f"🏆 Grade: {grade}")
        if per >= 80: 
            st.balloons()
            st.snow()
            st.success("🎉🎉 WOW! Tum Topper Ho! 🎉🎉")
        elif per >= 50:
            st.success("👏👏 Shabaash! Pass Ho Gaye! 👏👏")
        else:
            st.error("💪 Haar Mat Mano, Agli Baar Top Karogi! 💪")
    st.markdown("</div>", unsafe_allow_html=True)

# 3. AGE - ORANGE 🧡
elif choice == "🎂🧡 3. Age Calculator 🧡🎂":
    st.markdown("<h2 style='color:#FF8000; text-align:center;'>🎂🧡 Age Calculator 🧡🎂</h2>", unsafe_allow_html=True)
    st.markdown("<div style='background-color:#FFDAB9; padding:25px; border-radius:20px; border:3px solid #FF8000;'>", unsafe_allow_html=True)
    st.write("🎂🎈 Kitne Saal Ke Ho? Chalo Jane! 🎈")
    birth = st.number_input("🎂 Birth Year Likho 🎂", value=2005, min_value=1900, max_value=2026)
    if st.button("🎈🎂 AGE BATAO 🎂🎈", key="b3"):
        age = 2026 - birth
        st.success(f"🎉 Tumhari Age: {age} Saal Hai! 🎉")
        st.success(f"🎂🎈 Happy Birthday In Advance! 🎈🎂")
        st.balloons()
    st.markdown("</div>", unsafe_allow_html=True)

# 4. BMI - PINK 💖
elif choice == "💪💖 4. BMI Calculator 💖💪":
    st.markdown("<h2 style='color:#FF0080; text-align:center;'>💪💖 BMI Calculator 💖💪</h2>", unsafe_allow_html=True)
    st.markdown("<div style='background-color:#FFC0CB; padding:25px; border-radius:20px; border:3px solid #FF0080;'>", unsafe_allow_html=True)
    st.write("💪🥗 Healthy Ho Ya Nahi? Check Karo! 🥗💪")
    w = st.number_input("⚖️ Weight kg Me Likho ⚖️", value=50, key="bmi1")
    h = st.number_input("📏 Height Meter Me (1.6) 📏", value=1.6, key="bmi2")
    if st.button("💖✨ BMI CHECK KARO ✨💖", key="b4"):
        bmi = w / (h*h)
        st.success(f"💖 Tumhara BMI: {bmi:.2f} 💖")
        if bmi < 18.5: st.warning("😟 Underweight - Thoda Kha Pee Karo 🍔🥛")
        elif bmi < 25: st.success("🥰😍 Perfect! Tum Bilkul Healthy Ho! 😍🥰")
        else: st.warning("🏃 Thodi Exercise Karo, Healthy Raho! 🏃💪")
    st.markdown("</div>", unsafe_allow_html=True)

# 5. SHOPPING - PURPLE 💜
elif choice == "🛍️💜 5. Shopping Calculator 💜🛍️":
    st.markdown("<h2 style='color:#8000FF; text-align:center;'>🛍️💜 Shopping Calculator 💜🛍️</h2>", unsafe_allow_html=True)
    st.markdown("<div style='background-color:#DDA0DD; padding:25px; border-radius:20px; border:3px solid #8000FF;'>", unsafe_allow_html=True)
    st.write("🛍️🛒 Shopping Me Kitne Paise Bachenge? 💰")
    price = st.number_input("🏷️ Cheez Ki Price 💰", value=1000, key="d1")
    disc = st.number_input("🏷️ Discount % Kitna Hai? 🎉", value=20, key="d2")
    if st.button("💜🛍️ FINAL PRICE DEKHO 🛍️💜", key="b5"):
        save = (price * disc) / 100
        final = price - save
        st.success(f"💰🎉 Tumne {save} Rupay Bachaye! 🎉💰")
        st.success(f"🛍️ Final Price: {final} Rupay Only! 🛍️")
        st.balloons()
    st.markdown("</div>", unsafe_allow_html=True)

st.markdown("<h3 style='text-align:center; color:#FF0080;'>🌸💖 Thank You For Using My App! 💖🌸</h3>", unsafe_allow_html=True)
st.markdown("<h4 style='text-align:center;'>👑 Made By Tooba 👑 | 🏆 Best Project 🏆 | 🌈 2026 🌈</h4>", unsafe_allow_html=True)
