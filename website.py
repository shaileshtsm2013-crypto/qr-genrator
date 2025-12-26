import streamlit as st
import qrcode
st.set_page_config("QR GEN",page_icon="QR GEN.png")
st.title("QR CODE GENERATOR")

qr_data = st.text_input("Enter the link to generate")

if st.button("Generate QR Code"):
    if qr_data:
        img = qrcode.make(qr_data)
        img.save("random.png")
        st.image(image="random.png")

    else:
        st.warning("please enter the data to genarate code")

st.write("All copy rights resserved © 2025 shailesh")        

