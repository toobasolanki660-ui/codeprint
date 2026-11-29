import streamlit as st

st.title("Tooba AI - Smart Jawab")

def ai_jawab(sawal):
    s = sawal.lower()
    
    # Smart trick: Sawal se main lafz nikalo
    # Chahe jo bhi sawal ho, ye usi lafz se jawab bana dega
    
    # 1. Subject nikalna
    subjects = ["python", "bio", "biology", "computer", "loop", "variable", "cell", "human", "plant", "math", "science", "pakistan"]
    
    mila_hua_subject = ""
    for sub in subjects:
        if sub in s:
            mila_hua_subject = sub
            break
    
    # 2. Ab us subject se automatic jawab banana - Har sawal ka code nahi likhna para!
    if mila_hua_subject != "":
        return f"Tumne '{mila_hua_subject}' ke bare me poocha hai. '{mila_hua_subject}' ek bohat important topic hai. Iska basic concept ye hai ke ye hamari study ka main part hai. Isko easy me samjho to ye daily life me bohat use hota hai. Agar tum '{mila_hua_subject}' ko detail me samjhna chahti ho to iski definition, examples aur uses ko yaad karo."

    # 3. Agar koi subject bhi na mile to bhi jawab dega
    else:
        return f"Tumhara sawal hai: '{sawal}'. Ye bohat acha sawal hai! Koi bhi topic ho, usko samajhne ka best tareeqa ye hai ke pehle uska simple matlab samjho, phir uski example dekho, phir usko apni zuban me likho. Is se har sawal easy ho jayega."

naam = st.text_input("Naam likho")
sawal = st.text_input("Koi bhi sawal poucho")

if st.button("Jawab Do"):
    if sawal == "":
        st.warning("Sawal likho")
    else:
        j = ai_jawab(sawal)
        st.success(j)
