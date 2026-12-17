import streamlit as st
from groq import Groq
import PyPDF2
import io

st.title ('summerize')
uploaded_file = st.file_uploader('upload your PDF',type=['PDF'])  
client= Groq(api_key=st.secrets['api_key'])
if uploaded_file is not None:
    pdf_reader = PyPDF2.PdfReader(io.BytesIO(uploaded_file.read()))
    pdf_text = ''

    for page in pdf_reader.pages:
        pdf_text += page.extract_text() or ''

    if pdf_text.strip():
        st.info(f'text extracted from {len(pdf_reader.pages)}pages')
        text_from_pdf = pdf_text
    else:
        st.warning('there is no text in your pdf')
        text_from_pdf=''
else :
    text_from_pdf =''            


text=st.text_area('type your text', height=200 ,value =text_from_pdf)

if st.button('summerize'):
    if len(text.split())<10:
        st.warning('text is too short')
    else:
        with st.spinner('summerizing...'):
            respone = client.chat.completions.create(
                model= 'openai/gpt-oss-120b',
                messages=[{'role':'system','content':'you are  a helpful assistant,''summarize the text in the same language' },{'role':'user','content':text}]
            )
            st.success(respone.choices[0].message.content)

