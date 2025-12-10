import streamlit as st

# Halama utaam
st.title('aplikasi perhitungan luas bangun datar')
st.header('ini buatan anak SI')

menu = st.sidebar.selectbox('pilih aplikasi',['luas persegi','luas segitiga','luas lingkaran'])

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
    

elif menu == 'luas lingkaran':
    st.write('ini halaman untuk menghiting luas lingkaran')       