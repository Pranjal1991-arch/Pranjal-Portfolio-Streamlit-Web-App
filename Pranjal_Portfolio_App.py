import streamlit as st

# Title
st.title("👨‍🎓 Pranjal Gogoi - Profile")

# Basic Info
st.header("📌 About Me")
st.write("""
Hello! I am **Pranjal Gogoi**, a PhD Scholar in the Department of Electronics and Communication Engineering (ECE), NIT Silchar.
""")

# Education
st.header("🎓 Education")
st.write("""
- **PhD (Ongoing)**: Dept. of ECE, NIT Silchar  
- **M.Tech**: Communication Engineering, Dept. of ECE, NIT Nagaland  
  - Final Year Project: *Speech Signal Processing*  
- **B.Tech**: ECE, DUIET, Dibrugarh University  
""")

# Research Areas
st.header("🔬 Research Interests")
st.write("""
- Deep Learning  
- Computer Vision  
- Sign Language Recognition System  
- Translation Systems  
""")

# Personal Info
st.header("🏡 Personal Details")
st.write("""
- From: Bogapani T.E, Dist. Tinsukia  
- Place: Digboi, Assam  
""")

# Hobbies
st.header("🎯 Hobbies")
st.write("""
- 🏍️ Bike Riding  
- 🍳 Cooking  
- 🚗 Car Driving  
- 🎬 Watching Movies  
- 💻 Coding  
""")

# Interactive Section
st.header("💬 Fun Interaction")
option = st.selectbox(
    "What do you want to know more about?",
    ["Research", "Education", "Hobbies"]
)

if option == "Research":
    st.info("Working on cutting-edge AI applications in Computer Vision and Sign Language Translation.")
elif option == "Education":
    st.info("Strong academic background in Communication Engineering and Signal Processing.")
elif option == "Hobbies":
    st.info("Enjoys riding, cooking, movies, and exploring new tech!")

# Footer
st.write("---")
st.write("✨ Built with Streamlit")