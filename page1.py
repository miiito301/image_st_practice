#画像のアップロード

from PIL import Image
import streamlit as st
from save import st_render

st.header(':rainbow[元画像]')

def onchange():
    #key='_image_upload'の働きで、アップされたUploadFileオブジェクトをst.session_state._image_uploadに収容
    img=Image.open(st.session_state._image_upload) #収容されたオブジェクトをopenし、Imageオブジェクトに変換
    img.filename=st.session_state._image_upload.name #Imageオブジェクトにはfilenameプロパティがないので、ファイル名を補完
    st.session_state.image_upload=img   #main.pyからアクセスできるようimgを引き渡す


#ブラウザからサーバーにファイルをアップロード(max200MB)
#ウィジェットでは自動で識別子が生成されるが、同じ引数で関数を2回以上呼び出すと識別子がカブッてエラー起きる。
#keyで識別子を指定することで、ウィジェットの値が保存される。
st.file_uploader('画像ファイルをアップロードしてください',
    key='_image_upload', on_change=onchange) #イベントが発生したときに呼び出されるコールバック関数


if 'image_upload' in st.session_state:
    img=st.session_state.image_upload
    st.image(img)
    st_render(img)