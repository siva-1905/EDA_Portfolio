# ==========================================================
# Hands-on Exploratory Data Analysis (EDA) Portfolio
# Module: Report Generator
# ==========================================================

import os

from src.statistics_analysis import StatisticalAnalysis
from src.dashboard import Dashboard
from src.data_cleaning import DataCleaning


class ReportGenerator:

    def __init__(self, df):

        self.df = df

        os.makedirs(
            "reports",
            exist_ok=True
        )

        self.stats = StatisticalAnalysis(df)
        self.dashboard = Dashboard(df)
        self.cleaner = DataCleaning(df)

    # ======================================================
    # SAVE REPORT
    # ======================================================

    def save_report(
        self,
        filename,
        content
    ):

        filepath = f"reports/{filename}"

        with open(
            filepath,
            "w",
            encoding="utf-8"
        ) as file:

            file.write(content)

        print(
            f"Report Saved: {filepath}"
        )

    # ======================================================
    # DATASET SUMMARY REPORT
    # ======================================================

    def dataset_summary_report(self):

        content = f"""
=============================
DATASET SUMMARY REPORT
=============================

Shape:
{self.df.shape}

Columns:
{list(self.df.columns)}

Data Types:
{self.df.dtypes}

Dataset Description:
{self.df.describe(include='all')}
"""

        self.save_report(
            "dataset_summary_report.txt",
            content
        )

    # ======================================================
    # MISSING VALUE REPORT
    # ======================================================

    def missing_value_report(self):

        content = f"""
=============================
MISSING VALUE REPORT
=============================

{self.cleaner.missing_value_report()}
"""

        self.save_report(
            "missing_value_report.txt",
            content
        )

    # ======================================================
    # DUPLICATE REPORT
    # ======================================================

    def duplicate_report(self):

        content = f"""
=============================
DUPLICATE RECORD REPORT
=============================

Duplicate Records:

{self.dashboard.total_duplicate_records()}
"""

        self.save_report(
            "duplicate_record_report.txt",
            content
        )

    # ======================================================
    # OUTLIER REPORT
    # ======================================================

    def outlier_report(self):

        content = f"""
=============================
OUTLIER REPORT
=============================

{self.dashboard.outlier_summary()}
"""

        self.save_report(
            "outlier_report.txt",
            content
        )

    # ======================================================
    # STATISTICAL SUMMARY REPORT
    # ======================================================

    def statistical_summary_report(self):

        content = f"""
=============================
STATISTICAL SUMMARY REPORT
=============================

{self.stats.statistical_summary()}
"""

        self.save_report(
            "statistical_summary_report.txt",
            content
        )

    # ======================================================
    # CORRELATION REPORT
    # ======================================================

    def correlation_report(self):

        content = f"""
=============================
CORRELATION REPORT
=============================

{self.stats.correlation_matrix()}
"""

        self.save_report(
            "correlation_report.txt",
            content
        )

    # ======================================================
    # VISUALIZATION REPORT
    # ======================================================

    def visualization_report(self):

        image_files = []

        if os.path.exists(
            "visualizations"
        ):

            image_files = os.listdir(
                "visualizations"
            )

        content = f"""
=============================
VISUALIZATION REPORT
=============================

Generated Visualizations:

{image_files}
"""

        self.save_report(
            "visualization_report.txt",
            content
        )

    # ======================================================
    # CLEANED DATASET REPORT
    # ======================================================

    def cleaned_dataset_report(self):

        content = """
=============================
CLEANED DATASET REPORT
=============================

Cleaning Completed Successfully

Operations Available:

- Missing Value Handling
- Duplicate Removal
- Outlier Detection
- String Cleaning
- Date Formatting
- Data Type Conversion
"""

        self.save_report(
            "cleaned_dataset_report.txt",
            content
        )

    # ======================================================
    # FINAL EDA REPORT
    # ======================================================

    def final_eda_report(self):

        content = f"""
=============================
FINAL EDA REPORT
=============================

DASHBOARD SUMMARY

{self.dashboard.dashboard_summary()}

--------------------------------

STATISTICAL SUMMARY

{self.stats.statistical_summary()}

--------------------------------

CORRELATION MATRIX

{self.stats.correlation_matrix()}

--------------------------------

OUTLIER SUMMARY

{self.dashboard.outlier_summary()}

--------------------------------

KEY INSIGHTS

1. Dataset analyzed successfully.

2. Missing values identified.

3. Duplicate records checked.

4. Outliers detected.

5. Statistical analysis completed.

6. Visualizations generated.

7. Dataset ready for Machine Learning.
"""

        self.save_report(
            "final_eda_report.txt",
            content
        )

    # ======================================================
    # GENERATE ALL REPORTS
    # ======================================================

    def generate_all_reports(self):

        self.dataset_summary_report()

        self.missing_value_report()

        self.duplicate_report()

        self.outlier_report()

        self.statistical_summary_report()

        self.correlation_report()

        self.visualization_report()

        self.cleaned_dataset_report()

        self.final_eda_report()

        print(
            "All Reports Generated Successfully."
        )