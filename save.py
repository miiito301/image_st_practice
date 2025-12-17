
from io import BytesIO
from pathlib import PurePath
from PIL import Image


#Pillowがサポートする拡張子をリスト化
def get_extensions():
    return list(Image.registered_extensions().keys())


#ネットワークを介してダウンロードするので、バイナリストリームとしてバッファに保存
def image_to_bytes(pil_image, extension='.png'):
    filename=PurePath(pil_image.filename).with_suffix(extension).name   #拡張子の入れ替え
    buf=BytesIO()
    try:
        pil_image.save(buf, format=Image.registered_extensions()[extension])
        buf_bytes=buf.getvalue()
    except Exception as e:
        buf_bytes=None  #変換に失敗したらバイトはnone
    
    return (filename, buf_bytes)    #ファイル名とバイト形式の画像データのタプル返せる


def st_render(pil_image):
    import streamlit as st

    with st.sidebar:    #place all objects aside
        st.divider()    #水平線を引く
        with st.popover('画像フォーマットを選択'):  #ラジオボタンを開閉コンテナに格納
            extension=st.radio(
                label='変換先フォーマット',
                options=get_extensions(),   #関数で得た辞書のキーを選択肢に
                index=None, #初期値としてボタンを選択しない
                horizontal=True #ボタンを横並び
            )
        

        if extension:
            filename, buffer = image_to_bytes(pil_image,extension)
            if buffer is None:
                st.error(f"{extension}への変換ができません")
            else:
                st.download_button( #画像ダウンロードボタン（第一引数：ボタンに表示する文字列、第２引数：送信するデータ)
                    f'`{extension}`としてダウンロード(`{filename}`)',
                    buffer,
                    file_name=filename  #保存するときのファイル名
                )


if __name__=='__main__':
    import sys

    print(get_extensions())

    img=Image.open(sys.argv[1])
    filename,buf=image_to_bytes(img, extension='.jpg')
    print(f'filename:{img.filename} to {filename}')