import streamlit as st

st.set_page_config(page_title="Tooba's Calculator", layout="centered")

# Number input box ko color dene ka code
st.markdown("""
<style>
    /* Number box ka color */
    [data-testid="stNumberInput"] input {
        background-color: #E0F6FF !important;
        border: 2px solid #87CEEB !important;
        border-radius: 8px !important;
    }
    .pink-input input { background-color: #FFEBEE !important; border: 2px solid #FFB6C1 !important; }
    .yellow-input input { background-color: #FFFDE7 !important; border: 2px solid #FFFF99 !important; }
    .purple-input input { background-color: #F3E5F5 !important; border: 2px solid #DDA0DD !important; }
    .green-input input { background-color: #E8F5E9 !important; border: 2px solid #90EE90 !important; }
</style>
""", unsafe_allow_html=True)

st.title("Tooba's 5 in 1 Calculator 🧮")

choice = st.selectbox("Select Calculator", ["1. Simple Calculator", "2. Percentage Calculator", "3. Age Calculator", "4. BMI Calculator", "5. Discount Calculator"])

# 1. SKY BLUE - Number box bhi sky blue
if choice == "1. Simple Calculator":
    st.markdown('<div style="background-color:#87CEEB; padding:20px; border-radius:15px;"><h3>Simple Calculator ➕</h3></div>', unsafe_allow_html=True)
    st.markdown('<p style="color:#3498DB;"><b>Number boxes - Light Sky Blue</b></p>', unsafe_allow_html=True)
    n1 = st.number_input("First Number", value=0, key="s1")
    n2 = st.number_input("Second Number", value=0, key="s2")
    op = st.selectbox("Operation", ["+", "-", "*", "/"])
    if st.button("Calculate", key="b1"):
        ans = n1+n2 if op=="+" else n1-n2 if op=="-" else n1*n2 if op=="*" else n1/n2 if n2!=0 else None
        if ans is None:
            st.error("0 se divide nahi 😢")
        elif ans >= 0:
            st.success(f"Result: {ans} 😊")
        else:
            st.error(f"Result: {ans} 😢")

# 2. PINK - Number box pink
elif choice == "2. Percentage Calculator":
    st.markdown('<div style="background-color:#FFB6C1; padding:20px; border-radius:15px;"><h3>Percentage Calculator 📚</h3></div>', unsafe_allow_html=True)
    st.markdown("""
    <style>
    [data-testid="stNumberInput"] input { background-color: #FFEBEE !important; border: 2px solid #FFB6C1 !important; }
    </style>
    """, unsafe_allow_html=True)
    obt = st.number_input("Obtained Marks", value=0, key="p1")
    total = st.number_input("Total Marks", value=400, key="p2")
    if st.button("Calculate Percentage", key="b2"):
        per = (obt/total)*100
        if per >= 80: st.success(f"{per:.1f}% 😍😊 Topper!")
        elif per >= 50: st.success(f"{per:.1f}% 😊 Pass!")
        else: st.error(f"{per:.1f}% 😢 Fail")

# 3. YELLOW
elif choice == "3. Age Calculator":
    st.markdown('<div style="background-color:#FFFF99; padding:20px; border-radius:15px;"><h3>Age Calculator 🎂</h3></div>', unsafe_allow_html=True)
    st.markdown("""
    <style>
    [data-testid="stNumberInput"] input { background-color: #FFFDE7 !important; border: 2px solid #FBC02D !important; }
    </style>
    """, unsafe_allow_html=True)
    birth = st.number_input("Birth Year", value=2005, key="a1")
    if st.button("Calculate Age", key="b3"):
        st.success(f"Age: {2026-birth} years 😊")

# 4. PURPLE
elif choice == "4. BMI Calculator":
    st.markdown('<div style="background-color:#DDA0DD; padding:20px; border-radius:15px;"><h3>BMI Calculator 💪</h3></div>', unsafe_allow_html=True)
    st.markdown("""
    <style>
    [data-testid="stNumberInput"] input { background-color: #F3E5F5 !important; border: 2px solid #DDA0DD !important; }
    </style>
    """, unsafe_allow_html=True)
    w = st.number_input("Weight (kg)", value=50, key="bmi1")
    h = st.number_input("Height (meter)", value=1.6, key="bmi2")
    if st.button("Calculate BMI", key="b4"):
        bmi = w/(h*h)
        if bmi < 25 and bmi >= 18.5: st.success(f"BMI: {bmi:.2f} 😊")
        else: st.error(f"BMI: {bmi:.2f} 😢")

# 5. GREEN
elif choice == "5. Discount Calculator":
    st.markdown('<div style="background-color:#90EE90; padding:20px; border-radius:15px;"><h3>Discount Calculator 🛍️</h3></div>', unsafe_allow_html=True)
    st.markdown("""
    <style>
    [data-testid="stNumberInput"] input { background-color: #E8F5E9 !important; border: 2px solid #90EE90 !important; }
    </style>
    """, unsafe_allow_html=True)
    price = st.number_input("Original Price", value=1000, key="d1")
    disc = st.number_input("Discount %", value=20, key="d2")
    if st.button("Calculate Final Price", key="b5"):
        save = price*disc/100
        final = price-save
        st.success(f"Save: {save} | Final: {final} 😊")

st.caption("By Tooba | Number boxes also colorful | 2026")
