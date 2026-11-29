import streamlit as st

# 1. DICTIONARY - Jo tumne parha hai - Isme har sawal ka jawab hai
jawab_dict = {
    "python kiya hai": "Python ek programming language hai jo coding seekhne ke liye sab se easy hai.",
    "loop kiya hai": "Loop ek hi kaam ko baar baar karne ke liye use hota hai.",
    "variable kiya hai": "Variable me hum data save karte hain, jaise x = 10",
    "function kiya hai": "Function ek block hai jo kaam ko baar baar karne ke liye banate hain.",
    "list kiya hai": "List me hum boht sari cheezain ek sath rakhte hain, jaise [1,2,3]",
    "computer kiya hai": "Computer ek machine hai jo data ko process karti hai.",
    "photosynthesis kiya hai": "Photosynthesis wo process hai jisme plants sunlight se khana banate hain.",
    "pakistan ka capital kiya hai": "Pakistan ka capital Islamabad hai.",
    "2+2 kitna hai": "2 + 2 = 4 hota hai.",
}

# 2. FUNCTION - Jo tumne parha hai
def jawab_do(sawal):
    sawal = sawal.lower()
    
    # 3. LOOP + IF-ELSE - Jo tumne parha hai
    for key in jawab_dict:
        if key in sawal:
            return jawab_dict[key]
    
    # Agar sawal dictionary me na ho to ye wala jawab dega - HAR SAWAL KA JAWAB
    if "kaise" in sawal or "how" in sawal:
        return "Ye samajhne ke liye isko step by step karo, pehle chota part samjho phir bara."
    elif "kyun" in sawal or "why" in sawal:
        return "Iska reason ye hai ke har cheez ka ek rule hota hai, aur ye rule science aur logic se banta hai."
    elif "kya" in sawal or "what" in sawal:
        return "Ye ek bohat acha sawal hai! Iska matlab hai tum seekhna chahti ho. Is topic ko book me dobara parho, samajh aa jayega."
    elif "kitna" in sawal or "kab" in sawal:
        return "Iska jawab number aur time se related hai, apni book ka us chapter ka example dekho."
    else:
        return "Tumhara sawal hai: '" + sawal + "'. Iska jawab ye hai ke isko aaram se samjho, ye topic easy hai bas practice chahiye. Teacher se bhi pooch sakti ho!"

st.title("Online Tutor")

naam = st.text_input("Naam likho")
sawal = st.text_input("Koi bhi sawal poucho")

if st.button("Sawal Bhejo"):
    if naam == "" or sawal == "":
        st.warning("Pehle naam aur sawal likho")
    else:
        j = jawab_do(sawal)
        st.write("Bacha:", naam)
        st.write("Sawal:", sawal)
        st.success("Jawab: " + j)

        # 4. FILE HANDLING - Jo tumne parha hai
        try:
            with open("data.txt", "a") as f:
                f.write(naam + " : " + sawal + " : " + j + "\n")
        except:
            st.write("File error")
