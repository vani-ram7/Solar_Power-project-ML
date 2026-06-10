from pptx import Presentation

ppt = Presentation()

def add_slide(title, content):
    slide_layout = ppt.slide_layouts[1]
    slide = ppt.slides.add_slide(slide_layout)
    slide.shapes.title.text = title
    slide.placeholders[1].text = content

add_slide("Solar Power Prediction System",
          "Machine Learning Project using Weather Data")

add_slide("Problem Statement",
          "Predict solar energy output based on environmental conditions")

add_slide("Objective",
          "• Predict AC Power\n• Analyze weather impact\n• Build dashboard")

add_slide("Dataset",
          "Kaggle Solar Power Dataset\nFeatures: Temperature, Irradiation, Module Temp\nTarget: AC Power")

add_slide("ML Model",
          "Random Forest Regressor / Linear Regression")

add_slide("System Flow",
          "Weather Data → ML Model → Prediction → Dashboard")

add_slide("Results",
          "Accurate prediction of solar energy output")

add_slide("Conclusion",
          "Machine learning helps optimize renewable energy systems")

ppt.save("Solar_Power_Project.pptx")

print("PPT created successfully!")