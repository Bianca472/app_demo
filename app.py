import streamlit as st

# Titlul aplicației
st.title("Feedback studenți")

st.write("Completează formularul de mai jos:")

# Numele studentului
nume = st.text_input("Nume")

# Alegerea cursului
curs = st.selectbox(
    "Alege cursul",
    ["Programare", "Matematică", "Baze de date", "Rețele"]
)

# Evaluarea cursului
evaluare = st.slider(
    "Evaluarea cursului",
    min_value=1,
    max_value=5,
    value=3
)

# Comentariu
comentariu = st.text_area("Comentariu")

# Buton de trimitere
if st.button("Trimite feedback"):
    st.success("Feedback-ul a fost trimis cu succes!")

    # Afișăm și datele introduse
    st.write("Nume:", nume)
    st.write("Curs:", curs)
    st.write("Evaluare:", evaluare)
    st.write("Comentariu:", comentariu)
