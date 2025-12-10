import streamlit as st

# Halama utaam
st.title('aplikasi perhitungan luas bangun datar')
st.header('ini buatan anak SI')

menu = st.sidebar.selectbox('pilih aplikasi',['luas persegi','luas segitiga','luas lingkaran','luas persegi panjang'])

if menu == 'luas persegi':
    st.write(':blue[ini Halaman untuku menghitung luas persegi]')
    st.image('https://www.doyanblog.com/wp-content/uploads/2023/05/rumus-luas-persegi.jpg', caption='gambar persegi')
    sisi = st.number_input('silahkan masukan sisi', min_value=0)
    if st.button('hitung'):
        luas = sisi * sisi
        st.write(f'luas persegi adalah {luas}')


elif menu == 'luas segitiga':
    st.write('ini Halaman untuk menghitung luas segitiga ')
    st.image('https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTNCQRfB6OVBr0aDgzg1orw6dXxrAkbB_c5iw&s', caption='gambar segitiga')
    alas = st.number_input('silahkan masukan alas', min_value=0)
    tinggi = st.number_input('silahkan masukan tinggi', min_value=0)
    if st.button('hitung'):
        luas = 0,5 * alas * tinggi
        st.write(f'Luas segitiga dengan alas {alas} dan tinggi {tinggi} adalah: {luas}')

elif menu == 'luas lingkaran':
    st.write('ini halaman untuk menghiting luas lingkaran')
    jari_jari = st.number_input('silahkan masukan jari_jari', min_value=0)
    lingkaran = st.number_input('silahkan masukan lingkaran', min_value=0)
    if st.button('hitung'):
        luas = 22/7 * jari_jari * jari_jari 
        st.write(f'Luas lingakaran dengan Jari-jari: {jari_jari} dan Luas lingkaran: {luas}')

elif menu == 'luas persegi panjang':
    st.write('ini halaman untuk menghitung luas persegi panjang')
    panjang = st.number_input('silahkan masukan panjang', min_value=0) 
    lebar = st.number_input('silahkan masukan lebar', min_value=0)
    if st.button('hitung'):
        luas = panjang * lebar 
        st.write(f'Luas persegi panjang dengan panjang {panjang} dan lebar {lebar} adalah: {luas}')       
