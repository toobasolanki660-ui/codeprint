import streamlit as st

st.set_page_config(page_title="Tooba's Calculator", layout="centered")

# LIGHT COLORS
st.markdown("""
<style>
.main { background-color: #FFFBF5; }
h1 { color: #5D6D7E; text-align: center; font-size: 38px; }
.stButton>button { background-color: #AED6F1; color: #2C3E50; border-radius: 10px; width: 100%; font-weight: bold; border: 1px solid #AED6F1; }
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

# 1. SIMPLE - 1 emoji in heading
if choice == "1. Simple Calculator":
    st.markdown("<div style='background-color:#EBF5FB; padding:20px; border-radius:12px;'>", unsafe_allow_html=True)
    st.subheader("Simple Calculator ➕")
    c1, c2 = st.columns(2)
    with c1: n1 = st.number_input("First Number", value=0)
    with c2: n2 = st.number_input("Second Number", value=0)
    op = st.selectbox("Operation", ["+", "-", "*", "/"])
    if st.button("Calculate"):
        if op == "/" and n2 == 0:
            st.error("Cannot divide by zero 😢")
        else:
            if op == "+": ans = n1+n2
            if op == "-": ans = n1-n2
            if op == "*": ans = n1*n2
            if op == "/": ans = n1/n2
            if ans >= 0:
                st.success(f"Result: {ans} 😊")
            else:
                st.warning(f"Result: {ans} 😢 Negative a gaya")
    st.markdown("</div>", unsafe_allow_html=True)

# 2. PERCENTAGE - mood emoji
elif choice == "2. Percentage Calculator":
    st.markdown("<div style='background-color:#EAFAF1; padding:20px; border-radius:12px;'>", unsafe_allow_html=True)
    st.subheader("Percentage Calculator 📚")
    obt = st.number_input("Obtained Marks", value=0, min_value=0)
    total = st.number_input("Total Marks", value=400, min_value=1)
    if st.button("Calculate Percentage"):
        if obt > total:
            st.error("Marks zyada nahi ho sakte 😢")
        else:
            per = (obt / total) * 100
            grade = grade_calc(per)
            if per >= 80:
                st.success(f"Percentage: {per:.2f}% | Grade: {grade} 😍 Topper!")
                st.balloons()
            elif per >= 50:
                st.success(f"Percentage: {per:.2f}% | Grade: {grade} 😊 Pass ho gaye!")
            else:
                st.error(f"Percentage: {per:.2f}% | Grade: {grade} 😢 Mehnat karo")
    st.markdown("</div>", unsafe_allow_html=True)

# 3. AGE - mood emoji
elif choice == "3. Age Calculator":
    st.markdown("<div style='background-color:#FEF9E7; padding:20px; border-radius:12px;'>", unsafe_allow_html=True)
    st.subheader("Age Calculator 🎂")
    birth = st.number_input("Birth Year", value=2005, min_value=1900, max_value=2026)
    if st.button("Calculate Age"):
        age = 2026 - birth
        if age < 18:
            st.success(f"Your Age: {age} years 😊 Young!")
        elif age < 40:
            st.success(f"Your Age: {age} years 😎 Adult!")
        else:
            st.success(f"Your Age: {age} years 🙂 Experienced!")
    st.markdown("</div>", unsafe_allow_html=True)

# 4. BMI - mood emoji
elif choice == "4. BMI Calculator":
    st.markdown("<div style='background-color:#FDEDEC; padding:20px; border-radius:12px;'>", unsafe_allow_html=True)
    st.subheader("BMI Calculator 💪")
    w = st.number_input("Weight (kg)", value=50, min_value=1)
    h = st.number_input("Height (meter)", value=1.6, min_value=0.5)
    if st.button("Calculate BMI"):
        bmi = w / (h*h)
        if bmi < 18.5:
            st.warning(f"BMI: {bmi:.2f} 😢 Underweight")
        elif bmi < 25:
            st.success(f"BMI: {bmi:.2f} 😊 Healthy - Perfect!")
        else:
            st.warning(f"BMI: {bmi:.2f} 😟 Overweight - Exercise karo")
    st.markdown("</div>", unsafe_allow_html=True)

# 5. SHOPPING - mood emoji
elif choice == "5. Discount Calculator":
    st.markdown("<div style='background-color:#F4ECF7; padding:20px; border-radius:12px;'>", unsafe_allow_html=True)
    st.subheader("Discount Calculator 🛍️")
    price = st.number_input("Original Price", value=1000, min_value=0)
    disc = st.number_input("Discount %", value=20, min_value=0, max_value=100)
    if st.button("Calculate Final Price"):
        save = (price * disc) / 100
        final = price - save
        if disc >= 50:
            st.success(f"You Save: Rs. {save} 😍 Wah! Badi bachat!")
            st.success(f"Final Price: Rs. {final} 😊")
        elif disc >= 20:
            st.success(f"You Save: Rs. {save} 😊 Achi bachat!")
            st.success(f"Final Price: Rs. {final}")
        else:
            st.info(f"You Save: Rs. {save} 🙂 Thodi bachat")
            st.info(f"Final Price: Rs. {final}")
    st.markdown("</div>", unsafe_allow_html=True)

st.caption("Project by Tooba | 2026")
