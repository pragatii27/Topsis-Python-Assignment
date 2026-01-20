import streamlit as st
import pandas as pd
import os
import sys
from topsis.topsis import main as topsis_logic

# 1. The Title and File Upload [cite: 30, 31]
st.title("Topsis Web Service")
uploaded_file = st.file_uploader("Browse File....", type="csv")

# 2. Input Fields from your screenshot [cite: 32, 33, 34, 35, 36]
weights = st.text_input("Weights", "1,1,1,1")
impacts = st.text_input("Impacts", "+,+,+,-")
email_address = st.text_input("Email Id")

# 3. The Submit Button [cite: 37]
if st.button("Submit"):
    if uploaded_file and weights and impacts and email_address:
        # Check if email format looks okay [cite: 42]
        if "@" not in email_address or "." not in email_address:
            st.error("Format of email id must be correct") [cite: 42]
        else:
            # Save the file locally to process it
            with open("temp_input.csv", "wb") as f:
                f.write(uploaded_file.getbuffer())
            
            # Prepare arguments for your engine [cite: 6]
            sys.argv = ["topsis.py", "temp_input.csv", weights, impacts, "result.csv"]
            
            try:
                topsis_logic() # Run your code [cite: 3]
                st.success(f"Success! Result generated. Ready to mail to {email_address}") [cite: 39]
                # Note: To actually send the email, you'd add an SMTP function here.
            except Exception as e:
                st.error(f"Error: {e}")