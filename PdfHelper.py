from pypdf import PdfReader
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
import streamlit as st

llm=ChatGoogleGenerativeAI(model="gemini-2.5-flash")
st.title("File question answering system")
uploadfile=st.file_uploader("Upload ur pdf",type=["pdf"])
question=st.text_area("Ask a question about the pdf u entered",disabled=not uploadfile)
if uploadfile is not None:
  pdf=PdfReader(uploadfile)
  text=""
  for page in pdf.pages:
    text+=page.extract_text()
  st.write("Extracted Text: ",text)
  
  
