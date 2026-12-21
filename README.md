# Dashboard Presentasi Magnolia

Dashboard Streamlit berisi materi Regresi, Principal Component Regression (PCR), Partial Least Squares (PLS), serta perbandingan hasil.

## Menjalankan secara lokal

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy ke Streamlit Community Cloud

1. Upload `app.py`, `requirements.txt`, dan `README.md` ke root repository GitHub.
2. Buka https://share.streamlit.io/ dan login dengan GitHub.
3. Pilih **Create app** lalu pilih repository dan branch.
4. Isi **Main file path** dengan `app.py`.
5. Klik **Deploy**.

## Catatan isi

Angka PCR diambil dari dokumen penelitian Magnolia. Angka PLS diambil dari notebook analisis gabungan. Pastikan kesetaraan prosedur evaluasi PCR dan PLS sebelum menyimpulkan metode terbaik.
