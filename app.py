import streamlit as st

# 1. OOP - Class Based Project (Jo apne parha hai)
class SawalJawab:
    def __init__(self, naam, sawal):
        # Variables
        self.naam = naam
        self.sawal = sawal
        self.jawab = "Abhi jawab nahi aya"

    # Function
    def jawab_likho(self, jawab):
        self.jawab = jawab

# 2. File Handling + Exception Handling (Jo apne parha hai)
def save_karo(sawal_list):
    try:
        with open("sawal.txt", "w") as file:
            for s in sawal_list:
                file.write(s.naam + " | " + s.sawal + " | " + s.jawab + "\n")
    except Exception as e:
        st.write("File error:", e)

st.title("Online Tutor")

# 3. Data Structure - List
sawal_list = []

# 4. Student Part
st.header("Bacha - Sawal Pouche")
naam = st.text_input("Naam likho")
sawal = st.text_input("Sawal likho")

# 5. Conditional - If Else (Jo apne parha hai)
if st.button("Sawal Bhejo"):
    if naam != "" and sawal != "":
        # Class ka Object
        naya_sawal = SawalJawab(naam, sawal)
        sawal_list.append(naya_sawal)
        save_karo(sawal_list)
        st.success("Sawal save ho gaya!")
    else:
        st.warning("Naam aur Sawal dono likho")

# 6. Teacher Part
st.header("Teacher - Jawab De")
if len(sawal_list) == 0:
    st.info("Abhi koi sawal nahi hai")
else:
    # 7. Loop - For Loop (Jo apne parha hai)
    for s in sawal_list:
        st.write("Sawal:", s.sawal)
        st.write("Bacha:", s.naam)
        jawab = st.text_input("Jawab likho")
        if st.button("Jawab Bhejo"):
            s.jawab_likho(jawab)
            st.success("Jawab: " + s.jawab)
