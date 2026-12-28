import streamlit as st
import tensorflow as tf
import numpy as np
from PIL import Image

# Page configuration
st.set_page_config(
    page_title="Pneumonia Detection",
    page_icon="🩻",
    layout="centered"
)

st.title("🩻 Pneumonia Detection")
st.write("Upload a chest X-ray image for AI-based analysis.")

# Load trained model
@st.cache_resource
def load_model():
    return tf.keras.models.load_model("pneumonia_model.keras")

model = load_model()

# Image upload
uploaded_file = st.file_uploader(
    "Upload Chest X-ray",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    image = Image.open(uploaded_file).convert("L")

    st.subheader("Uploaded X-ray")
    st.image(image, caption="Chest X-ray", width=350)

    if st.button("Analyse X-ray"):

        # Preprocessing must match model training
        image = image.resize((150, 150))

        img_array = np.array(image).astype("float32") / 255.0
        img_array = img_array.reshape(1, 150, 150, 1)

        # Prediction
        prediction = float(
            model.predict(img_array, verbose=0)[0][0]
        )

        st.subheader("Analysis Result")

        st.metric(
            label="Model Pneumonia Score",
            value=f"{prediction * 100:.2f}%"
        )

        if prediction >= 0.5:
            st.error("Model prediction: PNEUMONIA")
        else:
            st.success("Model prediction: NORMAL")

        st.warning(
            "This is an educational AI model output, not a "
            "clinically validated probability or medical diagnosis. "
            "Consult a qualified medical professional."
        )
        