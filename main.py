from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
import streamlit as st

llm=ChatGoogleGenerativeAI(model="gemini-2.5-flash")
languages=["English","Telugu","Tamil","Hindi","French","German","Spanish"]
st.title("Language Translator")
scroll1=st.selectbox("Select the Language",
                    languages)
text=st.text_area("Enter your text here...",
             placeholder="enter text to translate",
             height=150)

scroll2=st.selectbox("Select the Languageto translate",
                    languages)

button=st.button("Translate",
                 disabled=not scroll1 or not scroll2 or not text )

if button:
    prompt=PromptTemplate.from_template("translate the following text {text} from {scroll1} language to {scroll2} language,and also give only translated words")
    P=prompt.invoke({"scroll1":scroll1,"scroll2":scroll2,"text":text})
    st.write(llm.invoke(P).content)