import streamlit as st
import cv2
import numpy as np
from PIL import Image

st.set_page_config(page_title="QR Code Detector", layout="centered")

st.title("📷 QR Code Detector using OpenCV")
st.write("Upload an image containing a QR code and extract its information instantly.")

# Upload image
uploaded_file = st.file_uploader("Upload Image", type=["png", "jpg", "jpeg", "bmp"])

def detect_qr(image):
    detector = cv2.QRCodeDetector()

    # Convert PIL image to OpenCV format
    img = np.array(image)
    img = cv2.cvtColor(img, cv2.COLOR_RGB2BGR)

    # Detect and decode
    data, bbox, _ = detector.detectAndDecode(img)

    if bbox is not None:
        bbox = bbox.astype(int)

        # Draw bounding box
        for i in range(len(bbox[0])):
            pt1 = tuple(bbox[0][i])
            pt2 = tuple(bbox[0][(i + 1) % len(bbox[0])])
            cv2.line(img, pt1, pt2, (0, 255, 0), 3)

        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

        return img, data

    return image, None


if uploaded_file is not None:
    image = Image.open(uploaded_file)

    st.image(image, caption="Uploaded Image", use_container_width=True)

    processed_img, qr_data = detect_qr(image)

    st.subheader("🔍 Result")

    if qr_data:
        st.success(f"QR Code Detected: {qr_data}")
        st.image(processed_img, caption="Detected QR Code", use_container_width=True)
    else:
        st.error("No QR Code found in the image.")