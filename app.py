import streamlit as st

st.set_page_config(page_title="Tooba's Calculator", layout="centered")

st.markdown("""
<style>
.main { background-color: #FFFFFF; }
h1 { color: #5D6D7E; text-align: center; }
.stButton>button { background-color: #AED6F1; color: #2C3E50; border-radius: 10px; width: 100%; font-weight: bold; }
</style>
""", unsafe_allow_html=True)

st.title("Tooba's 5 in 1 Calculator 🧮")

def grade_calc(per):
    if per >= 80: return "A+"
    elif per >= 70: return "A"
    elif per >= 60: return "B"
    elif per >= 50: return "C"
    else: return "Fail"

choice = st.selectbox("Select Calculator", 
    ["1. Simple Calculator", "2. Percentage Calculator", "3. Age Calculator", "4. BMI Calculator", "5. Discount Calculator"])

# 1. SKY BLUE BOX
if choice == "1. Simple Calculator":
    st.markdown("<div style='background-color:#87CEEB; padding:20px; border-radius:12px;'>", unsafe_allow_html=True)
    st.subheader("Simple Calculator ➕")
    c1, c2 = st.columns(2)
    with c1: n1 = st.number_input("First Number", value=0, key="s1")
    with c2: n2 = st.number_input("Second Number", value=0, key="s2")
    op = st.selectbox("Operation", ["+", "-", "*", "/"], key="op")
    if st.button("Calculate", key="b1"):
        if op == "/" and n2 == 0:
            st.markdown("<div style='background-color:#FADBD8; padding:12px; border-radius:8px; text-align:center;'><b>0 se divide nahi hota 😢</b></div>", unsafe_allow_html=True)
        else:
            if op == "+": ans = n1+n2
            if op == "-": ans = n1-n2
            if op == "*": ans = n1*n2
            if op == "/": ans = n1/n2
            # Hasna / Rona logic
            if ans >= 0:
                st.markdown(f"<div style='background-color:#D6EAF8; padding:12px; border-radius:8px; text-align:center;'><b>Result: {ans} 😊 Acha hai</b></div>", unsafe_allow_html=True)
            else:
                st.markdown(f"<div style='background-color:#FADBD8; padding:12px; border-radius:8px; text-align:center;'><b>Result: {ans} 😢 Negative</b></div>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

# 2. PINK BOX
elif choice == "2. Percentage Calculator":
    st.markdown("<div style='background-color:#FFB6C1; padding:20px; border-radius:12px;'>", unsafe_allow_html=True)
    st.subheader("Percentage Calculator 📚")
    obt = st.number_input("Obtained Marks", value=0, min_value=0, key="p1")
    total = st.number_input("Total Marks", value=400, min_value=1, key="p2")
    if st.button("Calculate Percentage", key="b2"):
        if obt > total:
            st.markdown("<div style='background-color:#FADBD8; padding:12px; border-radius:8px; text-align:center;'><b>Galat hai 😢 Marks zyada</b></div>", unsafe_allow_html=True)
        else:
            per = (obt / total) * 100
            grade = grade_calc(per)
            if per >= 80:
                st.markdown(f"<div style='background-color:#D5F5E3; padding:12px; border-radius:8px; text-align:center;'><b>{per:.1f}% | Grade {grade} 😍😊 Topper!</b></div>", unsafe_allow_html=True)
            elif per >= 50:
                st.markdown(f"<div style='background-color:#FEF9E7; padding:12px; border-radius:8px; text-align:center;'><b>{per:.1f}% | Grade {grade} 😊 Pass!</b></div>", unsafe_allow_html=True)
            else:
                st.markdown(f"<div style='background-color:#FADBD8; padding:12px; border-radius:8px; text-align:center;'><b>{per:.1f}% | Grade {grade} 😢 Fail</b></div>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

# 3. YELLOW BOX
elif choice == "3. Age Calculator":
    st.markdown("<div style='background-color:#FFFF99; padding:20px; border-radius:12px;'>", unsafe_allow_html=True)
    st.subheader("Age Calculator 🎂")
    birth = st.number_input("Birth Year", value=2005, min_value=1900, max_value=2026, key="a1")
    if st.button("Calculate Age", key="b3"):
        age = 2026 - birth
        if age <= 0:
            st.markdown(f"<div style='background-color:#FADBD8; padding:12px; border-radius:8px; text-align:center;'><b>Age: {age} 😢 Galat year</b></div>", unsafe_allow_html=True)
        else:
            st.markdown(f"<div style='background-color:#FEF9E7; padding:12px; border-radius:8px; text-align:center;'><b>Age: {age} years 😊</b></div>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

# 4. LIGHT PURPLE BOX
elif choice == "4. BMI Calculator":
    st.markdown("<div style='background-color:#DDA0DD; padding:20px; border-radius:12px;'>", unsafe_allow_html=True)
    st.subheader("BMI Calculator 💪")
    w = st.number_input("Weight (kg)", value=50, min_value=1, key="bmi1")
    h = st.number_input("Height (meter)", value=1.6, min_value=0.5, key="bmi2")
    if st.button("Calculate BMI", key="b4"):
        bmi = w / (h*h)
        if bmi < 18.5:
            st.markdown(f"<div style='background-color:#FADBD8; padding:12px; border-radius:8px; text-align:center;'><b>BMI: {bmi:.2f} 😢 Underweight</b></div>", unsafe_allow_html=True)
        elif bmi < 25:
            st.markdown(f"<div style='background-color:#D5F5E3; padding:12px; border-radius:8px; text-align:center;'><b>BMI: {bmi:.2f} 😊 Healthy!</b></div>", unsafe_allow_html=True)
        else:
            st.markdown(f"<div style='background-color:#FDEBD0; padding:12px; border-radius:8px; text-align:center;'><b>BMI: {bmi:.2f} 😟 Overweight</b></div>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

# 5. LIGHT GREEN BOX
elif choice == "5. Discount Calculator":
    st.markdown("<div style='background-color:#90EE90; padding:20px; border-radius:12px;'>", unsafe_allow_html=True)
    st.subheader("Discount Calculator 🛍️")
    price = st.number_input("Original Price", value=1000, min_value=0, key="d1")
    disc = st.number_input("Discount %", value=20, min_value=0, max_value=100, key="d2")
    if st.button("Calculate Final Price", key="b5"):
        save = (price * disc) / 100
        final = price - save
        if disc >= 50:
            st.markdown(f"<div style='background-color:#D5F5E3; padding:12px; border-radius:8px; text-align:center;'><b>Save: {save} | Final: {final} 😍😊 Badi bachat!</b></div>", unsafe_allow_html=True)
        elif disc >= 10:
            st.markdown(f"<div style='background-color:#FEF9E7; padding:12px; border-radius:8px; text-align:center;'><b>Save: {save} | Final: {final} 😊 Achi bachat</b></div>", unsafe_allow_html=True)
        else:
            st.markdown(f"<div style='background-color:#FADBD8; padding:12px; border-radius:8px; text-align:center;'><b>Save: {save} | Final: {final} 😢 Kam discount</b></div>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)
