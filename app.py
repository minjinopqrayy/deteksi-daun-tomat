import json
from pathlib import Path

import streamlit as st
from PIL import Image, ImageOps
from ultralytics import YOLO

DIR = Path(__file__).parent

st.set_page_config(page_title="Deteksi Penyakit Daun Tomat", page_icon="🍅", layout="wide")
st.title("Deteksi Penyakit Daun Tomat")
st.caption("UAS Pengolahan Citra Digital · YOLOv8s pre-trained (fine-tuning)")


@st.cache_resource
def muat_model():
    return YOLO(str(DIR / "best.pt"))


if not (DIR / "best.pt").exists():
    st.error("File best.pt belum ada. Letakkan bobot hasil training satu folder dengan app.py.")
    st.stop()

model = muat_model()
conf = st.sidebar.slider("Ambang keyakinan (confidence)", 0.05, 0.95, 0.25, 0.05)

metrik = DIR / "hasil_metrik.json"
if metrik.exists():
    st.sidebar.subheader("Performa model")
    st.sidebar.table(json.loads(metrik.read_text()))

sumber = st.radio("Sumber gambar", ["Upload file", "Kamera"], horizontal=True)
if sumber == "Upload file":
    berkas = st.file_uploader("Pilih foto daun tomat", type=["jpg", "jpeg", "png"])
else:
    berkas = st.camera_input("Ambil foto daun")

if berkas:
    gambar = ImageOps.exif_transpose(Image.open(berkas)).convert("RGB")
    hasil = model.predict(gambar, conf=conf, verbose=False)[0]

    kiri, kanan = st.columns(2)
    kiri.image(gambar, caption="Gambar asli")
    kanan.image(hasil.plot()[..., ::-1], caption="Hasil deteksi")

    if len(hasil.boxes) == 0:
        st.warning("Tidak ada objek terdeteksi. Coba turunkan ambang keyakinan.")
    else:
        st.table([{"Kelas": hasil.names[int(b.cls)], "Keyakinan": f"{float(b.conf):.1%}"}
                  for b in hasil.boxes])
