from groq import Groq
import traceback

import streamlit as st

# Read GROQ API key from Streamlit secrets for safety
GROQ_API_KEY = None
try:
    GROQ_API_KEY = st.secrets["GROQ_API_KEY"]
except Exception:
    pass

if GROQ_API_KEY:
    client = Groq(api_key=GROQ_API_KEY)
else:
    client = None
    st.warning("GROQ_API_KEY not found in Streamlit secrets. Please add it to .streamlit/secrets.toml or set it in your environment.")

st.title("📔 AI Mood Journal Analyzer")
st.write("please enter your journal entry for the day")

journal_entry = st.text_area("Today's Entry", height=200)

if st.button("Analyze Mood"):
    if journal_entry:
        with st.spinner("Analyzing..."):
            try:
                
                prompt = f"""
                Analyze the following markdown journal entry. 
                1. Identify the primary emotion.
                2. Extract 3 recurring themes.
                3. Provide a Sentiment Score from -1.0 to 1.0.
                4. Suggest a 'Mood-based Recommendation' (like a book, activity, or product) based on the tone.
                
                Journal Entry:
                {journal_entry}
                """
                if client is None:
                    raise RuntimeError("Groq client not configured. Please add GROQ_API_KEY to Streamlit secrets.")

                response = client.chat.completions.create(
                    messages=[{"role": "user", "content": prompt}],
                    model="llama-3.3-70b-versatile",
                )

               
                st.subheader("Your AI Analysis")
                st.markdown(response.choices[0].message.content)
            except Exception:
                err = traceback.format_exc()
              
                st.error("An error occurred while analyzing your entry. See details below:")
                st.code(err)
    else:
        st.warning("Please enter some text first!")
