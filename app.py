import streamlit as st

# ตั้งค่าหน้าจอสำหรับมือถือ
st.set_page_config(page_title="Funny AI Storyteller", page_icon="🎬")

st.title("🎬 AI Comedy Storyteller")
st.write("เปลี่ยนเรื่องตลกของคุณ ให้เป็นวิดีโอด้วย AI")

# สร้างช่องรับข้อความ
story_input = st.text_area("พิมพ์เรื่องตลกของคุณที่นี่:", placeholder="เช่น แมวส้มที่พยายามจะเป็นนินจา...")

# ปุ่มกด
if st.button("🚀 เริ่มสร้างวิดีโอ"):
    if story_input:
        st.info("กำลังเตรียมระบบ... กรุณารอสักครู่")
        st.success("หากคุณเห็นข้อความนี้ แปลว่าแอปของคุณพร้อมเชื่อมต่อ API แล้ว!")
    else:
        st.warning("กรุณาใส่เนื้อเรื่องก่อนนะครับ")