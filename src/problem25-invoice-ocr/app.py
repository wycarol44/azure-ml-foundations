
import streamlit as st
import json
import os

from invoice_extractor import (
    extract_text,
    extract_invoice_fields
)

from evaluator import (
    evaluate,
    calculate_overall_accuracy
)

st.set_page_config(
    page_title="Invoice OCR Analyzer",
    page_icon="📄",
    layout="wide"
)

st.title("Invoice OCR Extraction and Evaluation")

st.write(
    "Upload an invoice image, extract key information, "
    "and evaluate the results against ground truth."
)

uploaded_file = st.file_uploader(
    "Upload an invoice image",
    type=["png", "jpg", "jpeg"]
)

if uploaded_file:

    os.makedirs("temp", exist_ok=True)

    image_path = os.path.join(
        "temp", uploaded_file.name
    )

    with open(image_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    st.image(
        uploaded_file,
        caption="Uploaded Invoice",
        width=600
    )

    if st.button("Extract Invoice Data"):

        with st.spinner("Processing invoice..."):

            text = extract_text(image_path)
            extracted = extract_invoice_fields(text)

        st.subheader("1. OCR Extracted Text")
        st.text_area(
            "Raw OCR Output",
            text,
            height=200
        )

        st.subheader("2. Extracted Invoice Fields")
        st.json(extracted)

        st.subheader("3. Ground Truth Evaluation")

        with open("ground_truth.json") as f:
            ground_truth_data = json.load(f)

        expected = ground_truth_data.get(
            uploaded_file.name
        )

        if expected:

            df = evaluate(extracted, expected)

            accuracy = calculate_overall_accuracy(df)

            col1, col2 = st.columns(2)

            col1.metric(
                "Overall Field Accuracy",
                f"{accuracy:.1f}%"
            )

            col2.metric(
                "Correct Fields",
                f"{df['Correct'].sum()}/{len(df)}"
            )

            st.dataframe(
                df,
                use_container_width=True
            )

        else:
            st.warning(
                "No matching ground truth found. "
                "Add this invoice to ground_truth.json."
            )

        st.success("Invoice processing completed!")
