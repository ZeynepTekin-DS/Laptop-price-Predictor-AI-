import streamlit as st
import pandas as pd
import joblib

# 1. Page Configuration
st.set_page_config(page_title="Laptop Price Predictor", page_icon="💻", layout="wide")

# 2. MODEL LOADING (Cached for performance)
@st.cache_resource
def load_model():
    data = joblib.load('laptop_price.joblib')
    if isinstance(data, dict):
        return data['model'], data['features']
    return data, data.feature_names_in_.tolist()

model, features = load_model()

# 3. HEADER AND IMAGE
st.title("🚀 Advanced Laptop Price Prediction AI")

# Center the image using columns for a cleaner look
col_img_1, col_img_2, col_img_3 = st.columns([1, 2, 1])
with col_img_2:
    st.image("https://bluetowertech.com/wp-content/uploads/2023/03/best-laptop-medium.jpg", width=600, caption="Analyze Market Value with Precision")

st.markdown("---")

# 4. USER INTERFACE (Two-Column Layout Preserved)
st.write("### Enter Device Specifications")
st.markdown("<br>", unsafe_allow_html=True) 

col1, col2 = st.columns(2)

with col1:
    company = st.selectbox("Brand (Company)", [f.split('_')[1] for f in features if f.startswith('Company_')])
    typename = st.selectbox("Type (TypeName)", [f.split('_')[1] for f in features if f.startswith('TypeName_')])
    ram = st.select_slider("RAM (GB)", options=[2, 4, 6, 8, 12, 16, 24, 32, 64], value=8)
    weight = st.number_input("Weight (kg)", 0.5, 5.0, 2.0)

with col2:
    cpu = st.selectbox("Processor (CPU)", [f.split('_')[1] for f in features if f.startswith('Cpu_')])
    gpu = st.selectbox("Graphics Card (GPU)", [f.split('_')[1] for f in features if f.startswith('Gpu_')])
    os = st.selectbox("Operating System (OS)", [f.split('_')[1] for f in features if f.startswith('os_')])
    inches = st.slider("Screen Size (Inches)", 10.0, 18.0, 15.6)

st.markdown("---")

# 5. PREDICTION LOGIC (Unchanged)
if st.button("Predict Price", use_container_width=True):
    # Create an empty DataFrame with original feature sequence
    input_df = pd.DataFrame(0, index=[0], columns=features)
    
    # Assign numerical values
    input_df['Ram'] = ram
    input_df['Inches'] = inches
    input_df['Weight'] = weight
    
    # Activate One-Hot Encoding columns (Set selected to 1)
    for col in [f'Company_{company}', f'TypeName_{typename}', f'Cpu_{cpu}', f'Gpu_{gpu}', f'os_{os}']:
        if col in features:
            input_df[col] = 1
            
    # Perform Inference
    prediction = model.predict(input_df)
    
    # Display Results
    st.markdown("<br>", unsafe_allow_html=True)
    st.metric(label="Estimated Market Value", value=f"{round(float(prediction[0]), 2)} TL")