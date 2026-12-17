from io import BytesIO

import numpy as np
import streamlit as st
from PIL import Image, ImageOps, UnidentifiedImageError

from design import ASSETS, PAGES, ROOT, developer_card, section, stylesheet

LABELS = ("T-shirt/top", "Trouser", "Pullover", "Dress", "Coat", "Sandal", "Shirt", "Sneaker", "Bag", "Ankle boot")
st.set_page_config(page_title="Fashion-MNIST Studio", layout="wide")
style = "selvedge"
page = st.query_params.get("page", "home")
page = page if page in PAGES else "home"
st.html(stylesheet(style) + section(style, page))

@st.cache_resource
def load_classifier():
    from tensorflow.keras.models import load_model
    return load_model(ROOT / "fashion_mnist_model.h5", compile=False)

def prepare(image, background):
    # Alpha represents background; composite before luminance conversion.
    rgba = ImageOps.exif_transpose(image).convert("RGBA")
    base = Image.new("RGBA", rgba.size, "white" if background == "Light" else "black")
    gray = Image.alpha_composite(base, rgba).convert("L")
    edge = np.asarray(gray)
    border = np.concatenate((edge[0], edge[-1], edge[:, 0], edge[:, -1]))
    if background == "Light" or (background == "Automatic" and np.median(border) > 127):
        gray = ImageOps.invert(gray)
    return ImageOps.pad(gray, (28, 28), method=Image.Resampling.LANCZOS, color=0)

def prediction():
    left, right = st.columns([1.1, 1], gap="large")
    with left:
        st.subheader("Image input")
        source = st.radio("Choose an image", ["Upload", "Notebook sample"], horizontal=True)
        if source == "Upload":
            item = st.file_uploader("Upload one item on a plain background", type=["png", "jpg", "jpeg", "webp"], max_upload_size=12)
            if item is None:
                with right:
                    st.subheader("Prediction")
                    st.write("Add an image or choose the ankle boot from the notebook to see the result.")
                return
            file = BytesIO(item.getvalue())
            background = st.selectbox("Image background", ["Automatic", "Dark", "Light"])
        else:
            file = ASSETS / "sample.png"
            background = "Dark"
        try:
            with Image.open(file) as image:
                if image.width * image.height > 16000000:
                    st.error("Use an image under 16 megapixels.")
                    return
                small = prepare(image, background)
                preview = ImageOps.exif_transpose(image).convert("RGBA")
                preview.thumbnail((360, 320))
            st.image(preview, caption="Original image", width=min(300, max(140,preview.width)))
        except (UnidentifiedImageError, OSError, ValueError, Image.DecompressionBombError):
            st.error("This image could not be read. Try a PNG, JPEG or WebP image.")
            return
    with right:
        scores = load_classifier()(np.asarray(small, dtype="float32")[None, :, :, None] / 255, training=False).numpy()[0]
        ranked = np.argsort(scores)[::-1][:3]
        st.subheader(LABELS[ranked[0]])
        for i in ranked:
            st.write(f"{LABELS[i]} · {scores[i]:.1%}")
            st.progress(float(np.clip(scores[i], 0, 1)))
        with st.expander("View the 28 × 28 model input"):
            st.image(small.resize((168,168), Image.Resampling.NEAREST), caption="Grayscale input")
        st.caption("Scores compare the ten learned categories. Busy backgrounds and outfit photos can give misleading results.")

def contact():
    st.html(developer_card())

if page == "prediction":
    prediction()
elif page == "about":
    st.subheader("From pixels to a label")
    a,b = st.columns([1,1],gap="large")
    with a:
        st.markdown("**90.77% test accuracy** on 10,000 Fashion-MNIST images, as recorded in the training notebook. Test loss was 0.2562.")
        st.write("The model trained for 10 epochs using Adam and batches of 64. Of the 60,000 training images, 12,000 were reserved for validation.")
        st.markdown("**Output categories**")
        st.write(" · ".join(LABELS))
    with b:
        st.markdown("**How the CNN reads a garment**")
        st.write("Each image becomes 28 × 28 grayscale pixels scaled to [0, 1]. Two 3 × 3 convolutions learn 32 and 64 filters, each followed by 2 × 2 max pooling.")
        st.write("A 128-unit dense layer combines the features. Training used 30% dropout. The final softmax layer assigns a score to each category.")
        st.caption("A pair of jeans maps to Trouser. The evaluation used isolated dataset items, so accuracy on everyday photographs can differ.")
elif page == "contact":
    contact()
