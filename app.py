import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(page_title='Analisis Magnolia | Regresi, PCR & PLS', page_icon='📊', layout='wide')

# ---------- Theme ----------
st.markdown('''<style>
:root{--ink:#142b3b;--muted:#607482;--teal:#087e8b;--pale:#eaf5f5;--line:#dce7eb}
.block-container{padding-top:2rem;padding-bottom:3rem;max-width:1200px}
.hero{padding:2rem 2.2rem;border-radius:18px;background:linear-gradient(120deg,#102d40,#087e8b);color:white;margin-bottom:1.3rem}
.hero h1{font-size:2.2rem;margin:0 0 .5rem 0;color:white}.hero p{font-size:1.04rem;opacity:.94;margin:0}
.card{background:#f4f8fa;border:1px solid #e0e9ed;border-radius:13px;padding:1rem 1.1rem;margin:.45rem 0}
.kicker{color:#087e8b;font-weight:700;letter-spacing:.08em;text-transform:uppercase;font-size:.76rem}
.small{color:#607482;font-size:.9rem}.stTabs [data-baseweb="tab-list"]{gap:8px}
.stTabs [data-baseweb="tab"]{padding:10px 18px;border-radius:9px 9px 0 0}
</style>''', unsafe_allow_html=True)

# Data grounded in Magnolia research files/notebook.
PCR = {'n':150,'components':6,'r2':0.2729,'adj_r2':0.2424,'mae':2.3846,'mse':9.0113,'rmse':3.0019,'cv_r2':0.1361,'cv_mae':2.5363,'cv_rmse':3.1786,'variance':83.48,'f':8.9450,'f_p':'2.71 × 10⁻⁸'}
PLS = {'n':150,'components':1,'r2':0.2859,'mae':2.4563,'rmse':3.0350,'cv_rmse':3.1159}

st.markdown('''<div class="hero"><div class="kicker" style="color:#b9eeee">DASHBOARD PRESENTASI PENELITIAN</div>
<h1>Analisis Regresi, PCR, dan PLS</h1><p>Studi faktor diskon dan promosi terhadap kecenderungan pembelian impulsif pada e-commerce (Magnolia).</p></div>''', unsafe_allow_html=True)

with st.sidebar:
    st.title('Navigasi Materi')
    page = st.radio('Pilih pembahasan', ['Ringkasan penelitian','1. Regresi','2. Principal Component Regression','3. Partial Least Squares','4. Perbandingan & kesimpulan'])
    st.divider()
    st.caption('Dasar data penelitian')
    st.metric('Observasi', '150')
    st.caption('Prediktor: Q1–Q10  ·  Target: Q15')


def metric_row(items):
    cols=st.columns(len(items))
    for col,(label,value,helptext) in zip(cols,items):
        col.metric(label,value,help=helptext)

def section_title(kicker,title,desc):
    st.markdown(f'<div class="kicker">{kicker}</div><h2 style="margin-top:.2rem">{title}</h2><p class="small">{desc}</p>',unsafe_allow_html=True)

def note(title,body):
    st.markdown(f'<div class="card"><b>{title}</b><br>{body}</div>',unsafe_allow_html=True)

if page=='Ringkasan penelitian':
    section_title('Konteks penelitian','Gambaran umum penelitian','Memahami variabel, tujuan analisis, dan alasan penggunaan metode regresi berbasis komponen.')
    a,b=st.columns([1.1,1])
    with a:
        st.subheader('Tujuan analisis')
        st.write('Penelitian mengkaji hubungan faktor diskon dan promosi dengan kecenderungan pembelian impulsif. Sepuluh indikator Q1–Q10 digunakan untuk menjelaskan atau memprediksi Q15.')
        st.markdown('**Struktur variabel**')
        st.markdown('- **X (prediktor):** Q1 sampai Q10, indikator terkait diskon dan promosi.\n- **Y (target):** Q15, frekuensi pembelian tidak direncanakan dalam satu bulan terakhir.')
    with b:
        st.subheader('Alur analisis')
        st.markdown('''<div class="card">① <b>Regresi</b><br><span class="small">Memahami hubungan X dan Y serta dasar pemodelan.</span></div>
<div class="card">② <b>PCR</b><br><span class="small">PCA membentuk komponen utama, lalu komponen diregresikan terhadap Y.</span></div>
<div class="card">③ <b>PLS</b><br><span class="small">Komponen dibentuk dengan mempertimbangkan hubungan X terhadap Y.</span></div>''',unsafe_allow_html=True)
    st.subheader('Informasi dataset')
    metric_row([('Jumlah observasi','150','Data bersih yang digunakan dalam pemodelan'),('Prediktor','10','Q1–Q10'),('Variabel target','1','Q15')])
    note('Catatan interpretasi','Hasil statistik menunjukkan hubungan/asosiasi dan kemampuan prediksi. Hasil tersebut tidak dengan sendirinya membuktikan hubungan sebab-akibat.')

elif page=='1. Regresi':
    section_title('Bagian 1','Dasar regresi','Regresi menjadi landasan untuk memodelkan hubungan antara variabel prediktor dan variabel target.')
    st.subheader('Apa itu regresi?')
    st.write('Analisis regresi merupakan metode statistik untuk memodelkan hubungan antara satu variabel dependen (Y) dengan satu atau lebih variabel independen (X). Model digunakan untuk mengukur hubungan dan/atau memperkirakan nilai Y berdasarkan informasi pada X.')
    st.latex(r'Y=\beta_0+\beta_1X_1+\beta_2X_2+\cdots+\beta_pX_p+\varepsilon')
    st.markdown('| Simbol | Keterangan |\n|---|---|\n| Y | Variabel dependen/target |\n| X₁,…,Xₚ | Variabel independen/prediktor |\n| β₀ | Konstanta/intersep |\n| βᵢ | Koefisien regresi |\n| ε | Galat/residual |')
    st.subheader('Penerapan pada penelitian Magnolia')
    metric_row([('X','Q1–Q10','Indikator diskon dan promosi'),('Y','Q15','Frekuensi pembelian impulsif'),('Data','150','Observasi')])
    st.subheader('Tahapan analisis regresi')
    steps=[('1. Menentukan variabel','Menetapkan Q1–Q10 sebagai prediktor dan Q15 sebagai target.'),('2. Eksplorasi data','Memeriksa karakteristik, rentang, distribusi, dan hubungan antarvariabel.'),('3. Korelasi','Menilai arah serta kekuatan hubungan antarvariabel dan hubungan X dengan Y.'),('4. Multikolinearitas','Menggunakan VIF untuk menilai apakah prediktor saling berkorelasi secara berlebihan.'),('5. Pemodelan','Membentuk model regresi dan mengevaluasi koefisien serta kinerja model.'),('6. Evaluasi','Menafsirkan signifikansi, R², dan ukuran kesalahan prediksi.')]
    for t,d in steps: note(t,d)
    st.subheader('Temuan awal yang relevan')
    st.write('Korelasi tertinggi dengan Q15 pada tabel penelitian adalah Q9 (r = 0,420), diikuti Q8 (r = 0,403) dan Q5 (r = 0,388). Hubungan ini bersifat asosiasi, bukan bukti kausalitas.')
    st.write('Pemeriksaan VIF menghasilkan nilai 1,156–2,028 untuk Q1–Q10. Seluruhnya berada di bawah ambang 10 yang digunakan dalam dokumen, sehingga tidak ditemukan multikolinearitas serius berdasarkan kriteria tersebut.')
    note('Mengapa membahas PCR dan PLS?','Kedua metode merupakan pendekatan regresi berbasis komponen untuk merangkum prediktor. PCR membentuk komponen berdasarkan variasi X, sedangkan PLS membentuk komponen dengan mempertimbangkan kovariasi X dan Y. Keduanya dapat dipelajari sebagai pendekatan alternatif, tetapi hasil VIF penelitian ini tidak menunjukkan multikolinearitas serius.')

elif page=='2. Principal Component Regression':
    section_title('Bagian 2','Principal Component Regression (PCR)','PCR menggabungkan reduksi dimensi melalui PCA dengan pemodelan regresi menggunakan komponen utama.')
    st.subheader('Konsep dasar')
    st.write('Principal Component Regression (PCR) adalah metode regresi yang terlebih dahulu mengubah sejumlah prediktor asli menjadi komponen utama melalui Principal Component Analysis (PCA). Komponen terpilih kemudian digunakan sebagai prediktor dalam model regresi.')
    st.markdown('**Inti pendekatan:** PCA membentuk komponen yang menangkap variasi pada X; regresi selanjutnya menghubungkan komponen tersebut dengan Y.')
    st.latex(r'Z_k=a_{1k}X_1+a_{2k}X_2+\cdots+a_{pk}X_p')
    st.latex(r'Y=\beta_0+\beta_1Z_1+\cdots+\beta_mZ_m+\varepsilon')
    st.subheader('Tahapan PCR')
    for t,d in [('1. Standardisasi','Prediktor distandardisasi dengan Z-score agar perbedaan skala tidak mendominasi pembentukan komponen.'),('2. PCA','Mentransformasikan Q1–Q10 menjadi komponen utama yang saling tidak berkorelasi.'),('3. Pemilihan komponen','Komponen dipilih berdasarkan proporsi varians kumulatif. Penelitian mempertahankan komponen hingga varians kumulatif melampaui 80%.'),('4. Interpretasi loading','Loading menunjukkan kontribusi/keeratan variabel asli terhadap komponen; nilai absolut yang lebih besar menunjukkan hubungan lebih kuat.'),('5. Regresi komponen','Enam komponen terpilih digunakan sebagai prediktor untuk memodelkan Q15.'),('6. Evaluasi','Model dievaluasi melalui R², uji signifikansi, MAE, MSE, RMSE, dan cross-validation.')]: note(t,d)
    st.subheader('Hasil PCA: varians kumulatif')
    var=pd.DataFrame({'Komponen':['PC1','PC2','PC3','PC4','PC5','PC6'],'Varians (%)':[33.49,15.52,13.31,7.74,6.77,6.66],'Kumulatif (%)':[33.49,49.01,62.32,70.05,76.82,83.48]})
    st.dataframe(var,use_container_width=True,hide_index=True)
    fig=px.bar(var,x='Komponen',y='Kumulatif (%)',text='Kumulatif (%)',range_y=[0,100],title='Varians kumulatif enam komponen utama')
    fig.add_hline(y=80,line_dash='dash',annotation_text='Ambang 80%')
    st.plotly_chart(fig,use_container_width=True)
    note('Interpretasi PCA','Enam komponen menjelaskan 83,48% variasi total pada prediktor. PC1 menjelaskan proporsi terbesar, yaitu 33,49%.')
    st.subheader('Loading dominan setiap komponen')
    load=pd.DataFrame({'Komponen':['PC1','PC2','PC3','PC4','PC5','PC6'],'Variabel dengan loading absolut terbesar':['Q5','Q6','Q4','Q4','Q3','Q1'],'Loading absolut':[0.4035,0.5743,0.6333,0.6144,0.6123,0.6568]})
    st.dataframe(load,use_container_width=True,hide_index=True)
    st.caption('PC1 tidak memiliki loading dominan di atas 0,5; karena itu PC1 lebih tepat dipahami sebagai pola umum dari beberapa indikator.')
    st.subheader('Hasil regresi PCR')
    metric_row([('R²',f"{PCR['r2']:.4f}",'Proporsi variasi Q15 yang dijelaskan model'),('Adjusted R²',f"{PCR['adj_r2']:.4f}",'R² yang disesuaikan dengan jumlah prediktor'),('Komponen','6','Komponen utama yang digunakan'),('Observasi','150','Jumlah data')])
    coef=pd.DataFrame({'Komponen':['Konstanta','PC1','PC2','PC3','PC4','PC5','PC6'],'Koefisien':[3.9200,0.9545,-0.2380,-0.0999,0.4397,-0.3107,-0.1498]})
    st.dataframe(coef,use_container_width=True,hide_index=True)
    st.write('PC1 dan PC4 memiliki koefisien positif, sedangkan PC2, PC3, PC5, dan PC6 memiliki koefisien negatif. Berdasarkan uji t pada dokumen, hanya PC1 yang signifikan pada taraf 5%.')
    st.subheader('Evaluasi model PCR')
    metric_row([('MAE',f"{PCR['mae']:.4f}",'Rata-rata kesalahan absolut'),('MSE',f"{PCR['mse']:.4f}",'Rata-rata kuadrat kesalahan'),('RMSE',f"{PCR['rmse']:.4f}",'Akar rata-rata kuadrat kesalahan')])
    st.markdown('**Cross-validation 5-fold**')
    cvp=pd.DataFrame({'Metrik':['R²','MAE','RMSE'],'Nilai':[PCR['cv_r2'],PCR['cv_mae'],PCR['cv_rmse']]})
    st.dataframe(cvp,use_container_width=True,hide_index=True)
    note('Interpretasi hasil PCR',f"Model signifikan secara keseluruhan (OLS F-statistic = {PCR['f']:.4f}; p-value = {PCR['f_p']}). R² sebesar 0,2729 berarti model menjelaskan 27,29% variasi Q15 pada data pemodelan. Namun, R² cross-validation sebesar 0,1361 lebih rendah, sehingga kemampuan generalisasi model perlu diperhatikan.")

elif page=='3. Partial Least Squares':
    section_title('Bagian 3','Partial Least Squares (PLS) Regression','PLS membentuk komponen dari prediktor dengan mempertimbangkan keterkaitannya dengan variabel target.')
    st.subheader('Konsep dasar')
    st.write('Partial Least Squares (PLS) Regression merupakan metode regresi yang mereduksi sejumlah prediktor menjadi sejumlah kecil komponen laten. Berbeda dari PCA pada PCR yang berfokus memaksimalkan variasi X, PLS membentuk komponen dengan mempertimbangkan kovariasi antara X dan Y sehingga komponen diarahkan agar relevan untuk memprediksi target.')
    st.subheader('Perbedaan ide pembentukan komponen')
    c1,c2=st.columns(2)
    with c1: note('PCR / PCA','Komponen dibentuk untuk menjelaskan sebanyak mungkin variasi pada prediktor X. Informasi Y belum digunakan pada tahap pembentukan komponen.')
    with c2: note('PLS','Komponen dibentuk dengan memanfaatkan informasi hubungan X dengan Y, sehingga proses reduksi dimensi berorientasi pada prediksi target.')
    st.subheader('Tahapan PLS pada penelitian')
    for t,d in [('1. Menentukan X dan Y','Q1–Q10 menjadi prediktor dan Q15 menjadi target.'),('2. Membagi data','Data dibagi menjadi 80% training (120 observasi) dan 20% testing (30 observasi), random_state = 42.'),('3. Standardisasi','StandardScaler diterapkan di dalam pipeline agar parameter scaling dipelajari dari data training pada setiap fold.'),('4. Menentukan jumlah komponen','GridSearchCV menguji 1–10 komponen dengan KFold 5-fold dan memilih jumlah komponen berdasarkan RMSE cross-validation terendah.'),('5. Melatih model','Model PLS terbaik dilatih pada data training.'),('6. Evaluasi','Prediksi pada data testing dibandingkan dengan nilai aktual menggunakan MAE, RMSE, dan R².')]: note(t,d)
    st.subheader('Hasil pemodelan PLS')
    metric_row([('Komponen optimal','1','RMSE CV terendah pada proses pencarian'),('MAE',f"{PLS['mae']:.4f}",'Data testing'),('RMSE',f"{PLS['rmse']:.4f}",'Data testing'),('R²',f"{PLS['r2']:.4f}",'Data testing')])
    st.markdown('**Hasil validasi silang**')
    st.write(f"RMSE rata-rata 5-fold cross-validation untuk satu komponen: **{PLS['cv_rmse']:.4f}**.")
    note('Interpretasi MAE','MAE 2,4563 berarti rata-rata selisih absolut prediksi dengan nilai aktual Q15 sekitar 2,46 satuan. Semakin kecil MAE, semakin dekat prediksi dengan nilai aktual.')
    note('Interpretasi RMSE','RMSE 3,0350 menunjukkan besarnya kesalahan prediksi dengan penalti lebih besar pada kesalahan yang besar. Nilai ini lebih tinggi daripada MAE, yang mengindikasikan adanya sebagian prediksi dengan kesalahan relatif besar.')
    note('Interpretasi R²','R² 0,2859 berarti model menjelaskan sekitar 28,59% variasi Q15 pada data testing. Sekitar 71,41% variasi belum dijelaskan oleh model.')
    st.subheader('Cara membaca hasil prediksi')
    st.markdown('- **Aktual:** nilai Q15 yang benar-benar tercatat pada responden.\n- **Prediksi:** nilai Q15 yang diperkirakan model PLS.\n- **Residual:** aktual dikurangi prediksi. Residual positif berarti model memprediksi terlalu rendah; residual negatif berarti model memprediksi terlalu tinggi.')
    note('Kesimpulan PLS','Model dengan satu komponen memberikan RMSE cross-validation terendah pada pengujian jumlah komponen. Pada data testing, model memperoleh R² 0,2859, MAE 2,4563, dan RMSE 3,0350. Kemampuan prediksi masih terbatas dan masih terdapat variasi Q15 yang belum dijelaskan.')

else:
    section_title('Bagian 4','Perbandingan PCR dan PLS','Perbandingan angka perlu mempertimbangkan jenis evaluasi dan pembagian data yang digunakan.')
    comp=pd.DataFrame({'Metrik':['R²','MAE','RMSE'],'PCR':[PCR['r2'],PCR['mae'],PCR['rmse']],'PLS':[PLS['r2'],PLS['mae'],PLS['rmse']]})
    st.dataframe(comp,use_container_width=True,hide_index=True)
    st.caption('Angka PCR dan PLS di atas berasal dari hasil penelitian yang tersedia. Sebelum menyimpulkan pemenang, pastikan kedua model dievaluasi pada pembagian data dan prosedur yang sebanding.')
    fig=go.Figure()
    fig.add_trace(go.Bar(name='PCR',x=['R²','MAE','RMSE'],y=[PCR['r2'],PCR['mae'],PCR['rmse']]))
    fig.add_trace(go.Bar(name='PLS',x=['R²','MAE','RMSE'],y=[PLS['r2'],PLS['mae'],PLS['rmse']]))
    fig.update_layout(barmode='group',title='Perbandingan metrik PCR dan PLS',yaxis_title='Nilai metrik')
    st.plotly_chart(fig,use_container_width=True)
    st.subheader('Interpretasi perbandingan')
    note('R²','PLS memperoleh R² 0,2859, sedikit lebih tinggi daripada PCR 0,2729. Secara angka, PLS menjelaskan proporsi variasi target yang sedikit lebih besar pada evaluasi yang dilaporkan.')
    note('MAE','PCR memperoleh MAE 2,3846, lebih rendah daripada PLS 2,4563. Berdasarkan MAE, kesalahan absolut rata-rata PCR sedikit lebih kecil.')
    note('RMSE','PCR memperoleh RMSE 3,0019, sedikit lebih rendah daripada PLS 3,0350. Berdasarkan RMSE, PCR sedikit lebih baik dalam ukuran kesalahan yang memberi penalti lebih besar pada error besar.')
    st.subheader('Kesimpulan')
    st.write('Berdasarkan angka yang tersedia, PLS unggul tipis pada R², sedangkan PCR unggul tipis pada MAE dan RMSE. Selisihnya relatif kecil. Karena prosedur evaluasi kedua model perlu dipastikan sebanding, hasil ini belum cukup untuk menyatakan satu metode sebagai pemenang mutlak.')
    note('Catatan metodologis penting','PCR pada dokumen menggunakan enam komponen dan melaporkan evaluasi model serta cross-validation. PLS pada notebook menggunakan train-test split 80:20 dan pemilihan komponen melalui 5-fold cross-validation pada data training. Bandingkan performa secara final menggunakan split dan prosedur evaluasi identik.')

st.divider()
st.caption('Dashboard materi penelitian Magnolia · Q1–Q10 sebagai prediktor dan Q15 sebagai target · Angka disarikan dari dokumen penelitian dan notebook analisis yang tersedia.')
