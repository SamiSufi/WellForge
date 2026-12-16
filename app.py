from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title='WellForge | Completion Studio', page_icon='⚙', layout='wide', initial_sidebar_state='collapsed')
st.markdown('''<style>.block-container{padding:0;max-width:100%}header[data-testid="stHeader"]{background:transparent;height:0}iframe{display:block;border:0} [data-testid="stSidebar"]{display:none}</style>''',unsafe_allow_html=True)
components.html(Path(__file__).with_name('wellforge.html').read_text(encoding='utf-8'),height=850,scrolling=True)
