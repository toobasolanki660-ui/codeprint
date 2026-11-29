import streamlit as st

st.set_page_config(page_title="Tooba's Calculator", layout="centered")

st.title("Tooba's 5 in 1 Calculator 🧮")

choice = st.selectbox("Select Calculator", 
    ["1. Simple Calculator", "2. Percentage Calculator", "3. Age Calculator", "4. BMI Calculator", "5. Discount Calculator"])

# 1. SKY BLUE
if choice == "1. Simple Calculator":
    st.markdown("""
    <div style="background-color:#87CEEB !important; padding:25px; border-radius:15px; border:3px solid #3498DB;">
        <h3 style="color:#154360;">Simple Calculator ➕</h3>
    </div>
    """, unsafe_allow_html=True)
    with st.container():
        st.markdown('<div style="background-color:#D6EAF8; padding:15px; border-radius:10px; margin-top:10px;">', unsafe_allow_html=True)
        c1, c2 = st.columns(2)
        with c1: n1 = st.number_input("First Number", value=0, key="s1")
        with c2: n2 = st.number_input("Second Number", value=0, key="s2")
        op = st.selectbox("Operation", ["+", "-", "*", "/"], key="op")
        if st.button("Calculate", key="b1"):
            if op == "/" and n2 == 0:
                st.error("0 se divide nahi hota 😢")
            else:
                if op == "+": ans = n1+n2
                elif op == "-": ans = n1-n2
                elif op == "*": ans = n1*n2
                else: ans = n1/n2
                if ans >= 0:
                    st.success(f"Result: {ans} 😊")
                else:
                    st.error(f"Result: {ans} 😢")
        st.markdown('</div>', unsafe_allow_html=True)

# 2. PINK
elif choice == "2. Percentage Calculator":
    st.markdown("""
    <div style="background-color:#FFB6C1 !important; padding:25px; border-radius:15px; border:3px solid #F1948A;">
        <h3 style="color:#78281F;">Percentage Calculator 📚</h3>
    </div>
    """, unsafe_allow_html=True)
    with st.container():
        st.markdown('<div style="background-color:#FADBD8; padding:15px; border-radius:10px; margin-top:10px;">', unsafe_allow_html=True)
        obt = st.number_input("Obtained Marks", value=0, key="p1")
        total = st.number_input("Total Marks", value=400, key="p2")
        if st.button("Calculate Percentage", key="b2"):
            if obt > total:
                st.error("Marks zyada 😢")
            else:
                per = (obt/total)*100
                if per >= 80:
                    st.success(f"{per:.1f}% 😍😊 Topper!")
                elif per >= 50:
                    st.info(f"{per:.1f}% 😊 Pass!")
                else:
                    st.error(f"{per:.1f}% 😢 Fail")
        st.markdown('</div>', unsafe_allow_html=True)

# 3. YELLOW
elif choice == "3. Age Calculator":
    st.markdown("""
    <div style="background-color:#FFFF99 !important; padding:25px; border-radius:15px; border:3px solid #F7DC6F;">
        <h3 style="color:#7D6608;">Age Calculator 🎂</h3>
    </div>
    """, unsafe_allow_html=True)
    with st.container():
        st.markdown('<div style="background-color:#FEF9E7; padding:15px; border-radius:10px; margin-top:10px;">', unsafe_allow_html=True)
        birth = st.number_input("Birth Year", value=2005, key="a1")
        if st.button("Calculate Age", key="b3"):
            age = 2026 - birth
            if age > 0:
                st.success(f"Age: {age} years 😊")
            else:
                st.error(f"Age: {age} 😢")
        st.markdown('</div>', unsafe_allow_html=True)

# 4. LIGHT PURPLE
elif choice == "4. BMI Calculator":
    st.markdown("""
    <div style="background-color:#DDA0DD !important; padding:25px; border-radius:15px; border:3px solid #AF7AC5;">
        <h3 style="color:#4A235A;">BMI Calculator 💪</h3>
    </div>
    """, unsafe_allow_html=True)
    with st.container():
        st.markdown('<div style="background-color:#E8DAEF; padding:15px; border-radius:10px; margin-top:10px;">', unsafe_allow_html=True)
        w = st.number_input("Weight (kg)", value=50, key="bmi1")
        h = st.number_input("Height (meter)", value=1.6, key="bmi2")
        if st.button("Calculate BMI", key="b4"):
            bmi = w/(h*h)
            if bmi < 18.5:
                st.warning(f"BMI: {bmi:.2f} 😢 Underweight")
            elif bmi < 25:
                st.success(f"BMI: {bmi:.2f} 😊 Healthy")
            else:
                st.warning(f"BMI: {bmi:.2f} 😟 Overweight")
        st.markdown('</div>', unsafe_allow_html=True)

# 5. LIGHT GREEN
elif choice == "5. Discount Calculator":
    st.markdown("""
    <div style="background-color:#90EE90 !important; padding:25px; border-radius:15px; border:3px solid #52BE80;">
        <h3 style="color:#145A32;">Discount Calculator 🛍️</h3>
    </div>
    """, unsafe_allow_html=True)
    with st.container():
        st.markdown('<div style="background-color:#D5F5E3; padding:15px; border-radius:10px; margin-top:10px;">', unsafe_allow_html=True)
        price = st.number_input("Original Price", value=1000, key="d1")
        disc = st.number_input("Discount %", value=20, key="d2")
        if st.button("Calculate Final Price", key="b5"):
            save = price*disc/100
            final = price-save
            if disc >= 50:
                st.success(f"Save: {save} | Final: {final} 😍😊")
            elif disc >= 10:
                st.info(f"Save: {save} | Final: {final} 😊")
            else:
                st.error(f"Save: {save} | Final: {final} 😢 Kam discount")
        st.markdown('</div>', unsafe_allow_html=True)
