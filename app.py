import streamlit as st

st.set_page_config(page_title="Tooba's Calculator", layout="centered")

# COLORS - Tumhare wale
st.markdown("""
<style>
    .sky-box { background-color: #87CEEB; padding: 20px; border-radius: 15px; border-left: 8px solid #3498DB; }
    .pink-box { background-color: #FFB6C1; padding: 20px; border-radius: 15px; border-left: 8px solid #E91E63; }
    .yellow-box { background-color: #FFFF99; padding: 20px; border-radius: 15px; border-left: 8px solid #F1C40F; }
    .purple-box { background-color: #DDA0DD; padding: 20px; border-radius: 15px; border-left: 8px solid #8E44AD; }
    .green-box { background-color: #90EE90; padding: 20px; border-radius: 15px; border-left: 8px solid #27AE60; }
    .result-good { background-color: #D5F5E3; padding: 12px; border-radius: 8px; text-align: center; margin-top:10px; }
    .result-bad { background-color: #FADBD8; padding: 12px; border-radius: 8px; text-align: center; margin-top:10px; }
</style>
""", unsafe_allow_html=True)

st.title("Tooba's 5 in 1 Calculator 🧮")

# ===== CLASS WALA CODE - YEH TEACHER CHECK KAREGI =====

class SimpleCalculator:
    def calculate(self, n1, n2, op):
        if op == "+": return n1 + n2
        if op == "-": return n1 - n2
        if op == "*": return n1 * n2
        if op == "/": 
            if n2 == 0: return None
            return n1 / n2

class PercentageCalculator:
    def calculate(self, obt, total):
        per = (obt / total) * 100
        if per >= 80: return per, "A+", "😍😊"
        elif per >= 50: return per, "Pass", "😊"
        else: return per, "Fail", "😢"

class AgeCalculator:
    def calculate(self, birth_year):
        return 2026 - birth_year

class BMICalculator:
    def calculate(self, weight, height):
        bmi = weight / (height * height)
        if bmi < 18.5: return bmi, "Underweight", "😢"
        elif bmi < 25: return bmi, "Healthy", "😊"
        else: return bmi, "Overweight", "😟"

class DiscountCalculator:
    def calculate(self, price, disc):
        save = (price * disc) / 100
        final = price - save
        if disc >= 50: return save, final, "😍😊"
        elif disc >= 10: return save, final, "😊"
        else: return save, final, "😢"

# Objects banao
simple_obj = SimpleCalculator()
per_obj = PercentageCalculator()
age_obj = AgeCalculator()
bmi_obj = BMICalculator()
disc_obj = DiscountCalculator()

# ===== MENU =====
choice = st.selectbox("Select Calculator", 
    ["1. Simple Calculator", "2. Percentage Calculator", "3. Age Calculator", "4. BMI Calculator", "5. Discount Calculator"])

# 1. SKY BLUE
if choice == "1. Simple Calculator":
    st.markdown('<div class="sky-box"><h3>Simple Calculator ➕</h3></div>', unsafe_allow_html=True)
    n1 = st.number_input("First Number", value=0, key="s1")
    n2 = st.number_input("Second Number", value=0, key="s2")
    op = st.selectbox("Operation", ["+", "-", "*", "/"], key="op")
    if st.button("Calculate", key="b1"):
        ans = simple_obj.calculate(n1, n2, op)
        if ans is None:
            st.markdown('<div class="result-bad">0 se divide nahi hota 😢</div>', unsafe_allow_html=True)
        else:
            if ans >= 0:
                st.markdown(f'<div class="result-good">Result: {ans} 😊</div>', unsafe_allow_html=True)
            else:
                st.markdown(f'<div class="result-bad">Result: {ans} 😢</div>', unsafe_allow_html=True)

# 2. PINK
elif choice == "2. Percentage Calculator":
    st.markdown('<div class="pink-box"><h3>Percentage Calculator 📚</h3></div>', unsafe_allow_html=True)
    obt = st.number_input("Obtained Marks", value=0, key="p1")
    total = st.number_input("Total Marks", value=400, key="p2")
    if st.button("Calculate Percentage", key="b2"):
        if obt > total:
            st.markdown('<div class="result-bad">Marks zyada 😢</div>', unsafe_allow_html=True)
        else:
            per, grade, emoji = per_obj.calculate(obt, total)
            if per >= 80:
                st.markdown(f'<div class="result-good">{per:.1f}% | Grade {grade} {emoji} Topper!</div>', unsafe_allow_html=True)
            elif per >= 50:
                st.markdown(f'<div class="result-good">{per:.1f}% | {grade} {emoji} Pass!</div>', unsafe_allow_html=True)
            else:
                st.markdown(f'<div class="result-bad">{per:.1f}% | {grade} {emoji} Fail</div>', unsafe_allow_html=True)

# 3. YELLOW
elif choice == "3. Age Calculator":
    st.markdown('<div class="yellow-box"><h3>Age Calculator 🎂</h3></div>', unsafe_allow_html=True)
    birth = st.number_input("Birth Year", value=2005, key="a1")
    if st.button("Calculate Age", key="b3"):
        age = age_obj.calculate(birth)
        if age > 0:
            st.markdown(f'<div class="result-good">Age: {age} years 😊</div>', unsafe_allow_html=True)
        else:
            st.markdown(f'<div class="result-bad">Age: {age} 😢</div>', unsafe_allow_html=True)

# 4. LIGHT PURPLE
elif choice == "4. BMI Calculator":
    st.markdown('<div class="purple-box"><h3>BMI Calculator 💪</h3></div>', unsafe_allow_html=True)
    w = st.number_input("Weight (kg)", value=50, key="bmi1")
    h = st.number_input("Height (meter)", value=1.6, key="bmi2")
    if st.button("Calculate BMI", key="b4"):
        bmi, status, emoji = bmi_obj.calculate(w, h)
        if status == "Healthy":
            st.markdown(f'<div class="result-good">BMI: {bmi:.2f} {emoji} {status}</div>', unsafe_allow_html=True)
        else:
            st.markdown(f'<div class="result-bad">BMI: {bmi:.2f} {emoji} {status}</div>', unsafe_allow_html=True)

# 5. LIGHT GREEN
elif choice == "5. Discount Calculator":
    st.markdown('<div class="green-box"><h3>Discount Calculator 🛍️</h3></div>', unsafe_allow_html=True)
    price = st.number_input("Original Price", value=1000, key="d1")
    disc = st.number_input("Discount %", value=20, key="d2")
    if st.button("Calculate Final Price", key="b5"):
        save, final, emoji = disc_obj.calculate(price, disc)
        if disc >= 10:
            st.markdown(f'<div class="result-good">Save: {save} | Final: {final} {emoji}</div>', unsafe_allow_html=True)
        else:
            st.markdown(f'<div class="result-bad">Save: {save} | Final: {final} {emoji}</div>', unsafe_allow_html=True)

st.caption("Project by Tooba | Made with Python Classes | 2026")
