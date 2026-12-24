import streamlit as st
st.set_page_config(
    page_title="Tution",
    page_icon="😍",
    layout="wide"
)

st.title("Tuition class")
tab1,tab2,tab3=st.tabs(["main info","perks of joining","contact us"])
with tab1:
    st.header("brief info about us")
    st.subheader("timing and info as follows")
    col1,col2,col3=st.columns(3)
    with col1:
        st.write("teachers")
    with col2:
        st.write("timing")
    with col3:
        st.write("subjects")
    col_1,col_2,col_3=st.columns(3)
    with col_2:
        st.write("3:30 to 5:00")
    with col_1:
        st.write("Aayush sir, Preshit sir, Dhruv sir and Shital Maam")
    with col_3:
        st.write("Aayush sir == Maths and all sciences,")
    r1,r2,r3=st.columns(3)
    with r3:
        st.write("Preshit sir and Dhruv sir == Biology,")
    a1,a2,a3=st.columns(3)
    with a3:
        st.write("Shital maam == English")
    st.video("https://youtu.be/uFkA9H7cb1Y?si=ppMEQkDdfDK5KIbz")
    
    
with tab2:
    st.header("Perks of joining our tuition class")
    st.subheader("We provide the following perks to our students")
    col1,col2,col3=st.columns(3)
    with col1:
        st.write("batches for all students till grade 11")
    with col2:
        st.write("olympiad training")
    with col3:
        st.write("more than 25 years of experience")
with tab3:
    st.header("Contact us")
    email=st.text_input("Enter your email")
    phonenumber=st.number_input("Enter your phone number")
    if st.button("Submit"):
        st.success("Thank you for contacting us. We will reach out to you soon.")
    else:
        st.error("Please fill in your contact details and click submit.")
