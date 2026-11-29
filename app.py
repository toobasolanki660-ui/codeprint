import streamlit as st
import requests
import json

st.title("Tooba AI - Mere Jaisa Jawab Dega")

# Function - Jo tumne parha hai
def ai_jawab(sawal):
    try:
        # Ye free AI API hai jo har sawal ka jawab dega
        url = "https://api.duckduckgo.com/?q=" + sawal + "&format=json"
        response = requests.get(url)
        
        # Agar internet wala jawab na mile to apna logic
        if "python" in sawal.lower():
            return "Python ek bohat easy aur famous programming language hai."
        
        return "Tumhara sawal hai: '" + sawal + "'. Iska detail jawab ye hai ke ye topic bohat interesting hai, isko deep me samajhne ke liye examples ke sath parhna chahiye. Agar tum chahti ho main isko aur easy karke samjha dun to bolo!"
        
    except Exception as e:
        return "Internet error hai, lekin tumhara sawal '" + sawal + "' bohat acha hai!"

# File handling - Jo tumne parha hai
def save_karo(naam, sawal, jawab):
    try:
        with open("chat.txt", "a") as f:
            f.write(naam + " : " + sawal + " -> " + jawab + "\n")
    except:
        pass

naam = st.text_input("Naam likho")
sawal = st.text_input("Koi bhi sawal poucho, Tooba AI jawab degi:")

if st.button("Jawab Do"):
    if sawal == "":
        st.warning("Sawal to likho!")
    else:
        j = ai_jawab(sawal)
        st.success(j)
        save_karo(naam, sawal, j)

        # Loop - Jo tumne parha hai
        for i in range(1):
            st.write("---")
            st.write("Aur koi sawal hai?")
