from docx import Document

doc = Document()

doc.add_heading("Solar Power Prediction Project", 0)

doc.add_heading("Abstract", level=1)
doc.add_paragraph(
    "This project predicts solar power generation using machine learning based on weather conditions."
)

doc.add_heading("Introduction", level=1)
doc.add_paragraph(
    "Solar energy is a renewable resource but depends heavily on environmental factors."
)

doc.add_heading("Dataset", level=1)
doc.add_paragraph(
    "Kaggle Solar Power Dataset containing weather and generation data."
)

doc.add_heading("Methodology", level=1)
doc.add_paragraph(
    "Data preprocessing, model training, evaluation, and dashboard creation."
)

doc.add_heading("Machine Learning Model", level=1)
doc.add_paragraph(
    "Random Forest Regressor used for predicting AC power output."
)

doc.add_heading("Conclusion", level=1)
doc.add_paragraph(
    "The system successfully predicts solar power output and supports sustainability analysis."
)

doc.save("Solar_Power_Project_Report.docx")

print("Report created successfully!")