
import os
import streamlit as st
from dotenv import load_dotenv
from huggingface_hub import InferenceClient

# Load API token
load_dotenv()
token = os.getenv("HF_TOKEN")

# Page settings
st.set_page_config(
    page_title="AI Image Generator",
    page_icon="🎨"
)

st.title("🎨 AI Image Generator")
st.write("Convert your imagination into images!")

# Prompt input
prompt = st.text_area(
    "Enter your image description:",
    placeholder="A beautiful futuristic city at sunset..."
)

# Generate image
if st.button("Generate Image"):

    if not token:
        st.error("Please add your HF_TOKEN in the .env file.")

    elif not prompt.strip():
        st.warning("Please enter a description!")

    else:
        try:
            with st.spinner("AI is creating your image..."):

                client = InferenceClient(
                    provider="auto",
                    api_key=token
                )

                image = client.text_to_image(
                    prompt=prompt,
                    model="black-forest-labs/FLUX.1-schnell"
                )

            st.success("Image generated successfully!")

            st.image(
                image,
                caption="Your AI Generated Image",
                use_container_width=True
            )

            # Download image
            st.download_button(
                label="Download Image",
                data=image_to_bytes(image),
                file_name="generated_image.png",
                mime="image/png"
            )

        except Exception as e:
            st.error(f"Generation failed: {e}")
