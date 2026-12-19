# Data Cleaning & Visualization Project

A beginner-friendly Python project that cleans a raw student dataset and visualizes useful patterns.

## Features
- Detects missing values
- Removes duplicate records
- Handles numeric outliers using the IQR method
- Saves a cleaned CSV dataset
- Creates bar chart, histogram, and correlation heatmap

## Project Structure
```text
Data_Cleaning_Visualization_Project/
├── raw_dataset.csv
├── data_cleaning_visualization.py
├── requirements.txt
├── README.md
├── PROJECT_REPORT.md
└── outputs/
    ├── cleaned_dataset.csv
    ├── average_marks_by_department.png
    ├── attendance_distribution.png
    └── correlation_heatmap.png
```

## Requirements
Python 3.9 or later.

Install libraries:
```bash
pip install -r requirements.txt
```

## Run the Project
```bash
python data_cleaning_visualization.py
```

The cleaned dataset and graphs will be saved in the `outputs` folder.

## Dataset
`raw_dataset.csv` is a small illustrative sample dataset created for this project. It intentionally includes a missing value, a duplicate row, and an outlier so the cleaning steps can be demonstrated. It is not real student data.

## Methods
- Missing values: filled with the median of each numeric column.
- Duplicates: removed using `drop_duplicates()`.
- Outliers: capped at the IQR lower and upper bounds.
- Visualization: Matplotlib and Seaborn.

## Author
Add your name and department here.
