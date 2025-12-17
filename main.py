import streamlit as st



if 'image_upload' in st.session_state:  #imgが収容されているか？
    st.sidebar.markdown(f"ファイル:{st.session_state.image_upload.filename}")

if 'image_scale' in st.session_state:
    st.sidebar.markdown(f"リサイズ:{st.session_state.image_scale}")

if 'image_colors' in st.session_state:
    st.sidebar.markdown(f"色数:{st.session_state.image_colors}")


#第一引数にページを定義したオブジェクト列挙（リストor辞書）。
#リストの時は、メニュー項目がフラット|辞書の時は、キーが見出しとしてその値のリストが下に並ぶ
pg = st.navigation({
    '画像処理サービス':[ #要素が一つだけの辞書なので、１つだけの見出しの下に3つのページが並ぶ
        st.Page('page1.py',title='アップロード', icon='🆙'), #path to script(main.pyからの相対path)
        st.Page('page2.py',title='リサイズ',icon='📏'),
        st.Page('page3.py',title='ポスタリゼーション',icon='🎨')
        ]
})

pg.run() #render page