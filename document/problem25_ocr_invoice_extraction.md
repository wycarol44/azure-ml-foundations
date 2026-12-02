11. Conclusion
This project demonstrates how OCR and document understanding can convert unstructured invoice documents into structured, machine-readable data. By comparing extracted fields against ground truth, we can measure extraction accuracy, identify weaknesses, and improve document processing reliability.

This is useful in real-world applications such as accounts payable automation, healthcare billing, financial operations, and document management.

One important engineering lesson: OCR accuracy and information extraction accuracy are different. Tesseract might correctly recognize all the words in an invoice but still fail to identify which number represents the final amount due. Separating text recognition, field extraction, and evaluation makes the system easier to debug and improve.