# Hands-on Exploratory Data Analysis (EDA) Portfolio

## Project Overview

The **Hands-on Exploratory Data Analysis (EDA) Portfolio** is a beginner-friendly Python project that demonstrates the complete Exploratory Data Analysis workflow using multiple real-world datasets.

The project covers dataset loading, data cleaning, preprocessing, feature engineering, statistical analysis, visualization, dashboard generation, report creation, and cleaned dataset export.

The portfolio is designed to help learners understand how data is analyzed before Machine Learning model development.

---

## Background

Data is generated continuously from industries such as healthcare, education, finance, retail, social media, and business operations.

Before applying Machine Learning algorithms, it is important to:

* Understand dataset structure
* Identify missing values
* Detect inconsistencies
* Remove duplicates
* Detect outliers
* Analyze relationships between variables
* Generate meaningful insights

Exploratory Data Analysis (EDA) helps transform raw data into valuable information for decision-making.

---

## Project Objectives

The main objectives of this project are:

* Develop practical Exploratory Data Analysis skills
* Analyze multiple real-world datasets
* Perform data cleaning and preprocessing
* Generate statistical summaries
* Create meaningful visualizations
* Discover hidden patterns and trends
* Generate automated reports
* Prepare datasets for Machine Learning

---

# Features

## Dataset Import

The system supports:

* CSV Files
* Excel Files (.xlsx)
* User Uploaded Datasets

---

## Dataset Exploration

Users can:

* View Dataset Overview
* Display Dataset Dimensions
* Display Column Information
* Check Data Types
* View Summary Statistics

---

## Data Cleaning

The system supports:

* Missing Value Detection
* Missing Value Handling
* Duplicate Removal
* Outlier Detection
* Data Type Conversion
* Null Value Handling
* String Cleaning
* Date Formatting
* Feature Selection
* Feature Engineering

---

## Statistical Analysis

The application generates:

* Mean
* Median
* Mode
* Standard Deviation
* Variance
* Minimum Value
* Maximum Value
* Quartiles
* Percentiles
* Correlation Matrix
* Covariance Matrix
* Skewness
* Kurtosis

---

## Data Visualization

The application generates:

* Bar Chart
* Line Chart
* Pie Chart
* Histogram
* Box Plot
* Scatter Plot
* Heatmap
* Pair Plot
* Count Plot
* Violin Plot
* Density Plot
* Correlation Matrix Visualization

All visualizations are automatically saved in:

```
visualizations/
```

---

## Dashboard Features

The dashboard displays:

* Total Records
* Total Columns
* Missing Values
* Duplicate Records
* Numerical Features
* Categorical Features
* Correlation Heatmap
* Distribution Charts
* Outlier Summary
* Data Quality Score

---

## Search and Filtering

Users can filter data using:

* Column Name
* Data Type
* Numerical Range
* Date Range
* Category Values
* Missing Values
* Duplicate Records

---

## Report Generation

The application generates:

* Dataset Summary Report
* Missing Value Report
* Duplicate Record Report
* Outlier Report
* Statistical Summary Report
* Correlation Report
* Visualization Report
* Final EDA Report
* Cleaned Dataset Report

Reports are automatically saved in:

```
reports/
```

---

## Export Cleaned Dataset

The cleaned dataset can be exported automatically to:

```
cleaned_datasets/
```

---

# Supported Datasets

The portfolio includes analysis for the following datasets:

1. Student Performance Dataset
2. Sales Dataset
3. Employee Dataset
4. Customer Churn Dataset
5. House Price Dataset
6. Titanic Dataset
7. Iris Dataset
8. COVID-19 Dataset
9. Supermarket Sales Dataset
10. Netflix Movies Dataset

Additionally, users can upload their own datasets for analysis.

---

# Project Structure

```
EDA_Portfolio/
│
├── datasets/
│   ├── student_performance.csv
│   ├── sales.csv
│   ├── employee.csv
│   ├── customer_churn.csv
│   ├── house_price.csv
│   ├── titanic.csv
│   ├── iris.csv
│   ├── covid19.csv
│   ├── supermarket_sales.csv
│   └── netflix_movies.csv
│
├── cleaned_datasets/
│
├── reports/
│
├── visualizations/
│
├── src/
│   ├── data_loader.py
│   ├── data_cleaning.py
│   ├── feature_engineering.py
│   ├── statistics_analysis.py
│   ├── visualization.py
│   ├── dashboard.py
│   ├── filtering.py
│   └── report_generator.py
│
├── app.py
├── requirements.txt
└── README.md
```

---

# Technologies Used

## Programming Language

* Python

---

## Development Environment

* Jupyter Notebook
* Google Colab
* Visual Studio Code

---

## Libraries

* Pandas
* NumPy
* Matplotlib
* Seaborn
* Plotly
* SciPy
* Missingno

---

# Workflow

The project follows the complete EDA lifecycle:

1. Import Dataset
2. Load Data into Pandas DataFrame
3. Explore Dataset
4. Clean Data
5. Handle Missing Values
6. Remove Duplicates
7. Detect Outliers
8. Perform Statistical Analysis
9. Create Visualizations
10. Identify Insights
11. Generate Reports
12. Export Cleaned Dataset

---

# Installation

Install required packages:

```
pip install -r requirements.txt
```

---

# Running the Project

Run the application:

```
python app.py
```

Select:

```
1-10
```

for predefined datasets

or

```
11
```

to upload your own CSV or Excel dataset.

---

# Generated Outputs

## Visualizations

Saved inside:

```
visualizations/
```

Examples:

```
bar_chart.png
histogram.png
scatter_plot.png
heatmap.png
pairplot.png
```

---

## Reports

Saved inside:

```
reports/
```

Examples:

```
dataset_summary_report.txt
missing_value_report.txt
outlier_report.txt
final_eda_report.txt
```

---

## Cleaned Dataset

Saved inside:

```
cleaned_datasets/
```

Example:

```
cleaned_dataset.csv
```

---

# Expected Benefits

This project helps users:

* Understand real-world datasets
* Improve data cleaning skills
* Learn statistical analysis techniques
* Develop visualization skills
* Discover hidden patterns in data
* Build a strong Data Science portfolio
* Prepare datasets for Machine Learning
* Improve data-driven decision making

---

# Expected Outcome

The completed project functions as a beginner-friendly Exploratory Data Analysis (EDA) Portfolio that demonstrates the complete data analysis lifecycle.

The portfolio showcases:

* Data Collection
* Data Preprocessing
* Data Cleaning
* Feature Engineering
* Statistical Analysis
* Data Visualization
* Insight Generation
* Report Generation
* Dataset Export

The project serves as a strong foundation for future Machine Learning and Data Science applications.

---

# Author

**Hands-on Exploratory Data Analysis (EDA) Portfolio**

Developed using Python, Pandas, NumPy, Matplotlib, Seaborn, Plotly, SciPy, and Missingno.
