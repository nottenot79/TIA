import streamlit as st

st.title("Ex6: Grade/Mention System")

note = st.number_input(
    "Enter a grade between 0 and 20", min_value=0.0, max_value=20.0, step=0.5
)

if st.button("Get Mention"):
    if note < 0 or note > 20:
        st.error("Error: Grade must be between 0 and 20.")
    else:
        if note < 10:
            mention = "Ajourné"
        elif note < 12:
            mention = "Passable"
        elif note < 14:
            mention = "Assez bien"
        elif note < 16:
            mention = "Bien"
        else:
            mention = "Très bien"

        st.markdown(f"### Results")
        st.write(f"**Grade:** {note}")
        st.write(f"**Mention:** {mention}")
