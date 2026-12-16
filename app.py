from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title='WellForge | Completion Studio', page_icon='⚙', layout='wide', initial_sidebar_state='collapsed')
st.markdown('''<style>
.stApp{background:#f4f5f4}
.block-container{padding:0!important;max-width:100%!important}
header[data-testid="stHeader"]{background:transparent;height:0}
[data-testid="stSidebar"]{display:none}
[data-testid="stCustomComponentV1"] iframe,iframe[title="streamlit.components.v1.html"]{height:calc(100dvh - 8px)!important;min-height:0!important;display:block;border:0}
div[data-testid="stVerticalBlock"]{gap:0}
</style>''',unsafe_allow_html=True)
components.html(Path(__file__).with_name('wellforge.html').read_text(encoding='utf-8'),height=760,scrolling=True)
