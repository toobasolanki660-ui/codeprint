import streamlit as st

# Color Theme - Is se calculator colorful lagega
st.markdown("""
    <style>
    .main { background-color: #FFF0F5; }
    h1 { color: #FF1493; text-align: center; }
    h3 { color: #6A5ACD; }
    .stButton>button { background-color: #FF69B4; color: white; border-radius: 10px; width: 100%; }
    .stSelectbox { background-color: #E6E6FA; }
    </style>
""", unsafe_allow_html=True)

st.title("🌈 Tooba's 5 in 1 Calculator 🌈")

def simple_calc(a, b, op):
    if op == "+": return a + b
    if op == "-": return a - b
    if op == "*": return a * b
    if op == "/": return a / b if b != 0 else "Error"
    
def grade_calc(per):
    if per >= 80: return "A+"
    elif per >= 70: return "A"
    elif per >= 60: return "B"
    elif per >= 50: return "C"
    else: return "Fail"

choice = st.selectbox("✨ Konsa Calculator Chahiye? ✨", 
    ["1. Simple Calculator", "2. Percentage Calculator", "3. Age Calculator", "4. BMI Calculator", "5. Discount Calculator"])

if choice == "1. Simple Calculator":
    st.subheader("🧮 Simple Calculator")
    n1 = st.number_input("Pehla Number", value=0, key="s1")
    n2 = st.number_input("Dusra Number", value=0, key="s2")
    op = st.selectbox("Operation", ["+", "-", "*", "/"])
    if st.button("Calculate", key="b1"):
        ans = simple_calc(n1, n2, op)
        st.success(f"Jawab: {n1} {op} {n2} = {ans}")

elif choice == "2. Percentage Calculator":
    st.subheader("📚 Percentage + Grade Calculator")
    obt = st.number_input("Kitne marks aye?", value=0, key="p1")
    total = st.number_input("Total marks?", value=400, key="p2")
    if st.button("Percentage Nikalo", key="b2"):
        per = (obt / total) * 100
        grade = grade_calc(per)
        st.success(f"Percentage: {per:.2f}%")
        st.success(f"Grade: {grade}")
        if per >= 80: st.balloons()

elif choice == "3. Age Calculator":
    st.subheader("🎂 Age Calculator")
    birth = st.number_input("Birth Year", value=2005, min_value=1900, max_value=2026)
    if st.button("Age Nikalo", key="b3"):
        age = 2026 - birth
        st.success(f"Tumhari Age: {age} Saal 🎉")

elif choice == "4. BMI Calculator":
    st.subheader("💪 BMI Calculator")
    w = st.number_input("Weight kg me", value=50, key="bmi1")
    h = st.number_input("Height meter me (1.6)", value=1.6, key="bmi2")
    if st.button("BMI Nikalo", key="b4"):
        bmi = w / (h*h)
        st.success(f"Tumhara BMI: {bmi:.2f}")
        if bmi < 18.5: st.warning("Underweight")
        elif bmi < 25: st.success("Normal - Healthy! 🥰")
        else: st.warning("Overweight")

elif choice == "5. Discount Calculator":
    st.subheader("🛍️ Discount Calculator")
    price = st.number_input("Cheez ki Price", value=1000, key="d1")
    disc = st.number_input("Discount %", value=20, key="d2")
    if st.button("Final Price Nikalo", key="b5"):
        save = (price * disc) / 100
        final = price - save
        st.success(f"Tumne {save} Rupay Bachaye! 💰")
        st.success(f"Final Price: {final} Rupay")
