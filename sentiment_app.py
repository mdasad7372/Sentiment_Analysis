import streamlit as st # type: ignore
from transformers import pipeline # type: ignore

import os
os.environ["TRANSFORMERS_NO_TF"] = "1"   # Disable TensorFlow usage

def load_pipeline():
    return pipeline(task="text-classification",
                    model="distilbert-base-uncased-finetuned-sst-2-english",
                    framework="pt")

sentiment_pipeline = load_pipeline()


st.write("Welcome to my App")

st.title("Enter a sentence or phrase to determine its sentiment")

#input from users

user_input=st.text_area("Enter text here")

# analyze sentiment when the user provides input

if st.button("Analyze sentiment"):
    if user_input.strip():
        result  = sentiment_pipeline(user_input)
        sentiment = result[0]["label"]
        confidence = result[0]["score"]
        st.write(f"**sentiment:**{sentiment}")
        st.write(f"**confidence score:**{confidence:.2f}")
    else:
        st.waning("please enter some text for analysis")    