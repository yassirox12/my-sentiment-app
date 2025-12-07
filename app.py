import streamlit as st
from textblob import TextBlob

# 1. L 3onwan dyal Site
st.title("🤖 Sentiment Analyzer App")
st.write("Marhba! Kteb ay jumla b English w ana n3tik 'Vibe' dyalha.")

# 2. Zone de texte (fin tktb)
user_text = st.text_input("Kteb hna:")

# 3. Boutona
if st.button("Analyze"):
    # Hna fin kaykhdm l Logic
    if user_text:
        blob = TextBlob(user_text)
        score = blob.sentiment.polarity
        
        st.write("---") # Ster fa sil
        st.write(f"**Score:** {round(score, 2)}")
        
        if score > 0:
            st.success("Natija: POSITIVE 😄 (Far7an)")
        elif score < 0:
            st.error("Natija: NEGATIVE 😡 (M9l9)")
        else:
            st.warning("Natija: NEUTRAL 😐 (3adi)")
    else:
        st.write("3afak kteb chi 7aja b3da!")