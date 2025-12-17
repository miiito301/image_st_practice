#ポスタリゼーション(256色に減らす、gif化で疑似的に)

from PIL import Image, ImageFilter
import streamlit as  st
from save import st_render

st.header(':rainbow[ポスタリゼーション]')

colors=st.number_input('色数',min_value=2,max_value=256, #数値入力フィールド
    value=256,step=1,key='image_colors')    #keyでsession_stateに使うキーを指定。state_session.image_colorsでこの値にアクセス可能


if 'image_upload' in st.session_state:
    img=st.session_state.image_upload
    mode_filter=ImageFilter.ModeFilter(size=7)  #最頻値フィルターを取得
    filtered=img.filter(mode_filter)    #フィルターを掛ける
    poster=filtered.quantize(colors=colors)  #減色
    poster.filename=st.session_state.image_upload.filename
    st.image(poster)

    st_render(poster) #画像のフォーマット変換とダウンロード