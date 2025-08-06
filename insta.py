import streamlit as st
import pandas as pd
from datetime import datetime

# Initialize a session state to store viewer data
if 'viewers' not in st.session_state:
    st.session_state.viewers = []

# Function to log viewer information
def log_viewer():
    viewer_info = {
        'timestamp': datetime.now(),
        'ip_address': st.query_params.get('ip', ['unknown'])[0],  # Get IP address
        'instagram_id': st.query_params.get('instagram_id', ['unknown'])[0],  # Get Instagram ID
    }
    st.session_state.viewers.append(viewer_info)

# Log the viewer when the app is accessed
log_viewer()

# Display the viewer count and details
st.title("Instagram Viewers Tracker")
st.write("Number of viewers: ", len(st.session_state.viewers))

if st.session_state.viewers:
    viewers_df = pd.DataFrame(st.session_state.viewers)
    st.write(viewers_df)

# Optionally, you can provide a link to your Instagram
st.write("[Visit my Instagram](https://www.instagram.com/its_rupesh_)")

