# ==========================================================
# Hands-on Exploratory Data Analysis (EDA) Portfolio
# Module: Dashboard
# ==========================================================

import pandas as pd
import numpy as np


class Dashboard:

    def __init__(self, df):

        self.df = df

    # ======================================================
    # TOTAL RECORDS
    # ======================================================

    def total_records(self):

        return len(self.df)

    # ======================================================
    # TOTAL COLUMNS
    # ======================================================

    def total_columns(self):

        return len(self.df.columns)

    # ======================================================
    # MISSING VALUES
    # ======================================================

    def total_missing_values(self):

        return int(
            self.df.isnull().sum().sum()
        )

    # ======================================================
    # DUPLICATE RECORDS
    # ======================================================

    def total_duplicate_records(self):

        return int(
            self.df.duplicated().sum()
        )

    # ======================================================
    # NUMERICAL FEATURES
    # ======================================================

    def numerical_features(self):

        return list(
            self.df.select_dtypes(
                include=np.number
            ).columns
        )

    # ======================================================
    # CATEGORICAL FEATURES
    # ======================================================

    def categorical_features(self):

        return list(
            self.df.select_dtypes(
                exclude=np.number
            ).columns
        )

    # ======================================================
    # OUTLIER SUMMARY (IQR)
    # ======================================================

    def outlier_summary(self):

        numeric_cols = self.df.select_dtypes(
            include=np.number
        ).columns

        summary = {}

        for col in numeric_cols:

            q1 = self.df[col].quantile(0.25)
            q3 = self.df[col].quantile(0.75)

            iqr = q3 - q1

            lower = q1 - (1.5 * iqr)
            upper = q3 + (1.5 * iqr)

            outliers = self.df[
                (self.df[col] < lower)
                |
                (self.df[col] > upper)
            ]

            summary[col] = len(outliers)

        return pd.DataFrame(
            summary.items(),
            columns=[
                "Column",
                "Outlier Count"
            ]
        )

    # ======================================================
    # DATA QUALITY SCORE
    # ======================================================

    def data_quality_score(self):

        total_cells = (
            self.df.shape[0]
            *
            self.df.shape[1]
        )

        missing_pct = (
            self.total_missing_values()
            /
            total_cells
        ) * 100

        duplicate_pct = (
            self.total_duplicate_records()
            /
            len(self.df)
        ) * 100

        outlier_df = self.outlier_summary()

        total_outliers = (
            outlier_df["Outlier Count"]
            .sum()
        )

        outlier_pct = (
            total_outliers
            /
            total_cells
        ) * 100

        score = (
            100
            - missing_pct
            - duplicate_pct
            - outlier_pct
        )

        return round(
            max(score, 0),
            2
        )

    # ======================================================
    # COMPLETE DASHBOARD SUMMARY
    # ======================================================

    def dashboard_summary(self):

        return {
            "Total Records":
                self.total_records(),

            "Total Columns":
                self.total_columns(),

            "Missing Values":
                self.total_missing_values(),

            "Duplicate Records":
                self.total_duplicate_records(),

            "Numerical Features":
                len(
                    self.numerical_features()
                ),

            "Categorical Features":
                len(
                    self.categorical_features()
                ),

            "Data Quality Score":
                self.data_quality_score()
        }