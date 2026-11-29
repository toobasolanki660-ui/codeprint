import streamlit as st

# 1. CLASS - Jo apne parha hai
class Student:
    def __init__(self, naam, sawal):
        self.naam = naam
        self.sawal = sawal

# 2. FUNCTION - Jo apne parha hai
def jawab_do(sawal):
    # 3. VARIABLE + IF-ELSE - Jo apne parha hai
    if "python" in sawal.lower():
        return "Python ek programming language hai."
    elif "loop" in sawal.lower():
        return "Loop kaam ko repeat karta hai."
    else:
        return "Teacher ka jawab: Ye bohat acha sawal hai!"

# 4. LIST - Data Structure jo apne parha hai
sawal_list = []

st.title("Online Tutor")
st.header("Bacha Sawal Pouche")

naam = st.text_input("Naam likho")
sawal = st.text_input("Sawal likho")

if st.button("Sawal Bhejo"):
    # 5. CONDITIONAL
    if naam == "" or sawal == "":
        st.warning("Pehle naam aur sawal likho")
    else:
        # Object
        s1 = Student(naam, sawal)
        sawal_list.append(s1)
        
        # 6. FILE HANDLING + EXCEPTION HANDLING
        try:
            with open("data.txt", "w") as f:
                f.write(s1.naam + " ne poocha: " + s1.sawal)
        except:
            st.write("File error")

        # 7. LOOP - Jo apne parha hai
        for item in sawal_list:
            st.write("Sawal:", item.sawal)
            st.write("Bacha:", item.naam)
            j = jawab_do(item.sawal)
            st.success("Jawab: " + j)
