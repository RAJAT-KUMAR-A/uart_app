import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="BCH + UART System", layout="wide")

st.title("BCH(31,6) + UART Integrated System")

with open("Uart_BCH.html", "r", encoding="utf-8") as f:
    html_content = f.read()

components.html(html_content, height=900, scrolling=True)
