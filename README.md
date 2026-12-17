# UAS Pengolahan Citra Digital: Deteksi Penyakit Daun Tomat

Model: YOLOv8s pre-trained, di-fine-tune pada dataset Roboflow `tomato-n9beu` versi 3.

## 1. Training, validasi, testing
1. Buka notebook di Google Colab, pilih Runtime > Change runtime type > T4 GPU.
2. Run all, tempel API key Roboflow saat diminta.
3. `hasil_uas.zip` akan terunduh. Unduh juga notebook (File > Download > .ipynb) dan taruh di folder proyek.

## 2. Menjalankan web di laptop (VSCode)
Ekstrak `hasil_uas.zip`, buka foldernya, lalu:

    pip install -r requirements.txt
    streamlit run app.py

Web terbuka di http://localhost:8501

## 3. Push ke GitHub dan deploy
Buat repository kosong di github.com, lalu di folder proyek:

    git init
    git add app.py requirements.txt packages.txt README.md best.pt hasil_metrik.json UAS_Deteksi_Daun_Tomat.ipynb
    git commit -m "UAS PCD deteksi daun tomat"
    git branch -M main
    git remote add origin https://github.com/USERNAME/NAMA-REPO.git
    git push -u origin main

Lalu buka https://share.streamlit.io, login dengan GitHub, buat app baru, pilih repo tersebut,
branch `main`, file `app.py`, kemudian Deploy.

## 4. Stego (sisipkan file ke gambar lewat CMD, Windows)
Taruh `cover.jpg` (gambar bebas) dan `hasil_uas.zip` dalam satu folder, buka CMD di folder itu:

    copy /b cover.jpg + hasil_uas.zip stego.jpg

Ketik di Command Prompt, bukan PowerShell. Cek hasilnya:
- Klik dua kali `stego.jpg`: tampil sebagai gambar biasa.
- Klik kanan > Open with 7-Zip atau WinRAR (atau ubah salinannya menjadi `.zip`): isi file muncul.

Kirim `stego.jpg` sebagai file/dokumen. WhatsApp "foto" atau media sosial akan mengompres
gambar sehingga file tersembunyi hilang.
