from transformers import pipeline
import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st


# loading my pre-trained model, gets all the emotion probabilities for analysis later
emotion_analyzer = pipeline("text-classification", model="j-hartmann/emotion-english-distilroberta-base", return_all_scores=True)

# my interface 
st.title("🧠 Emotion Journal Analyser")
st.write("Track your emotional progress through journal entries (AI-powered).")
st.write("Here to help you understand your emotions, let's get through this together.")

st.markdown(
    "<span style='color:red'>⚠️ Warning: This app is for educational purposes only and is not a replacement for professional mental health care. AI predictions are not always accurate, so please consult a qualified professional if you have concerns.</span>",
    unsafe_allow_html=True
)

entry = st.text_area("**What did you do today and how are you feeling?:**")

if st.button("Analyse Emotion"):
    if entry:
        results = emotion_analyzer(entry)[0]
        df = pd.DataFrame(results)
        df = df.sort_values(by="score", ascending=False)
        
        # Display my users emotion results
        st.write("### Emotion Breakdown:")
        st.bar_chart(df.set_index("label")["score"])

        # This saves the users entry & emotion
        journal_entry = {"text": entry, "top_emotion": df.iloc[0]["label"]}
        st.session_state.setdefault("journal", []).append(journal_entry)

        # A visual tracker of our users emotions over time
        # gives an analysis of users most feeled emotion 
        if "journal" in st.session_state and len(st.session_state["journal"]) > 1:
            st.write("### Emotion Trends Over Time")
            data = pd.DataFrame(st.session_state["journal"])
            emotion_counts = data["top_emotion"].value_counts()
            fig, ax = plt.subplots()
            emotion_counts.plot(kind="bar", ax=ax)
            st.pyplot(fig)

        with st.sidebar:
            st.title("💡 About")
            st.write("""
            This app analyses journal entries using AI emotion detection.
            Built by **Yasmin Jones**, Software Developer.
            """)


