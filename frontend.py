import streamlit as st
import requests

# Set page config for a wider, more professional layout
st.set_page_config(page_title="Scribble to Digital", page_icon="✍️", layout="wide")

# ==========================================
# UI Activity 4.3: Sidebar Navigation
# ==========================================
st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to", ["Home", "Process Notes"])

# ==========================================
# UI Activity 4.1 & 4.3: Home Page Layout
# ==========================================
if page == "Home":
    st.title("✍️ Transform Your Handwritten Notes Into Smart Digital Content")
    st.write("Convert messy notes into clean text and structured to-do lists using OCR and AI.")
    
    st.markdown("---")
    
    # Feature Cards Section using Columns
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.info("📁 Upload Notes")
        st.write("• Accept handwritten image\n• Supports JPG, PNG, JPEG\n• Instant preview")
        
    with col2:
        st.info("🧠 Smart Correction")
        st.write("• Fixes spelling mistakes\n• Uses contextual AI logic\n• Improves readability")
        
    with col3:
        st.info("✅ To-Do Extraction")
        st.write("• Identifies action items\n• Converts tasks into list format\n• Separates notes from tasks")

# ==========================================
# UI Activity 4.2 & 4.4: Processing Page
# ==========================================
elif page == "Process Notes":
    st.title("⚙️ Handwritten Notes Processing")
    
    # Image Upload Section
    uploaded_file = st.file_uploader(
        "Upload handwritten notes image", 
        type=["png", "jpg", "jpeg"]
    )
    
    if uploaded_file:
        # Image Preview
        st.image(uploaded_file, caption="Image Preview", width="stretch")
        
        col1, col2 = st.columns([1, 5])
        with col1:
            convert_btn = st.button("Convert to Digital ✨")
            
        if convert_btn:
            # User Feedback: Spinner (Activity 4.5)
            with st.spinner("Processing image and applying AI magic..."):
                
                # Send HTTP POST request to the Flask backend API
                files = {"file": (uploaded_file.name, uploaded_file.getvalue(), uploaded_file.type)}
                
                try:
                    response = requests.post("http://localhost:5000/api/process", files=files)
                    
                    if response.status_code == 200:
                        result = response.json()
                        st.success("Processing Complete!")
                        
                        st.markdown("---")
                        
                        # Display Cleaned Text
                        st.subheader("📄 Clean Digital Text & To-Do List")
                        st.text_area("AI Output", result["clean_text"], height=300)
                        
                        st.markdown("---")
                        st.subheader("💾 Export Options")
                        
                        # Activity 4.4: Export Interface Buttons
                        btn_col1, btn_col2 = st.columns(2)
                        
                        with btn_col1:
                            st.download_button(
                                label="Download Clean Text (.txt)",
                                data=result["clean_text"],
                                file_name="digital_notes.txt",
                                mime="text/plain"
                            )
                            
                        with btn_col2:
                            # Simple CSV generation from the clean text
                            csv_data = "Notes Data\n" + result["clean_text"].replace('\n', ',')
                            st.download_button(
                                label="Download Task List (.csv)",
                                data=csv_data,
                                file_name="task_list.csv",
                                mime="text/csv"
                            )
                            
                    else:
                        # Parse and display the specific error message returned by the Flask backend
                        error_data = response.json()
                        st.error(f"⚠️ Process Failed: {error_data.get('error', 'Unknown server error')}")
                        
                except requests.exceptions.ConnectionError:
                    st.error("🚨 Connection Failed! Make sure your Flask backend (`python app.py`) is running in another terminal.")