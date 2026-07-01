# ==========================================================
# Hands-on Exploratory Data Analysis (EDA) Portfolio
# Module: Data Cleaning
# ==========================================================

import pandas as pd
import numpy as np
from scipy import stats


class DataCleaning:

    def __init__(self, df):
        self.df = df

    # ======================================================
    # MISSING VALUE DETECTION
    # ======================================================

    def missing_value_report(self):

        report = pd.DataFrame({
            "Missing Count": self.df.isnull().sum(),
            "Missing Percentage":
                round(
                    (self.df.isnull().sum() / len(self.df)) * 100,
                    2
                )
        })

        return report.sort_values(
            by="Missing Count",
            ascending=False
        )

    # ======================================================
    # HANDLE MISSING VALUES
    # ======================================================

    def fill_mean(self):

        numeric_cols = self.df.select_dtypes(
            include=np.number
        ).columns

        for col in numeric_cols:
            self.df[col] = self.df[col].fillna(
                self.df[col].mean()
            )

        return self.df

    def fill_median(self):

        numeric_cols = self.df.select_dtypes(
            include=np.number
        ).columns

        for col in numeric_cols:
            self.df[col] = self.df[col].fillna(
                self.df[col].median()
            )

        return self.df

    def fill_mode(self):

        for col in self.df.columns:

            if self.df[col].isnull().sum() > 0:

                mode_value = self.df[col].mode()

                if len(mode_value) > 0:
                    self.df[col] = self.df[col].fillna(
                        mode_value[0]
                    )

        return self.df

    def forward_fill(self):

        self.df = self.df.ffill()

        return self.df

    def backward_fill(self):

        self.df = self.df.bfill()

        return self.df

    def drop_missing_rows(self):

        self.df = self.df.dropna()

        return self.df

    # ======================================================
    # DUPLICATE DETECTION
    # ======================================================

    def duplicate_count(self):

        return self.df.duplicated().sum()

    def remove_duplicates(self):

        before = len(self.df)

        self.df = self.df.drop_duplicates()

        after = len(self.df)

        removed = before - after

        print(f"{removed} duplicate rows removed.")

        return self.df

    # ======================================================
    # OUTLIER DETECTION (IQR METHOD)
    # ======================================================

    def detect_outliers_iqr(self):

        numeric_cols = self.df.select_dtypes(
            include=np.number
        ).columns

        outlier_summary = {}

        for col in numeric_cols:

            q1 = self.df[col].quantile(0.25)
            q3 = self.df[col].quantile(0.75)

            iqr = q3 - q1

            lower = q1 - (1.5 * iqr)
            upper = q3 + (1.5 * iqr)

            outliers = self.df[
                (self.df[col] < lower) |
                (self.df[col] > upper)
            ]

            outlier_summary[col] = len(outliers)

        return pd.DataFrame(
            outlier_summary.items(),
            columns=["Column", "Outlier Count"]
        )

    # ======================================================
    # OUTLIER DETECTION (Z SCORE)
    # ======================================================

    def detect_outliers_zscore(self):

        numeric_df = self.df.select_dtypes(
            include=np.number
        )

        z_scores = np.abs(
            stats.zscore(
                numeric_df,
                nan_policy='omit'
            )
        )

        outlier_rows = (z_scores > 3).any(axis=1)

        return self.df[outlier_rows]

    # ======================================================
    # DATA TYPE CONVERSION
    # ======================================================

    def convert_to_datetime(self, column):

        self.df[column] = pd.to_datetime(
            self.df[column],
            errors="coerce"
        )

        return self.df

    def convert_to_category(self, column):

        self.df[column] = self.df[column].astype(
            "category"
        )

        return self.df

    # ======================================================
    # STRING CLEANING
    # ======================================================

    def clean_string_columns(self):

        string_cols = self.df.select_dtypes(
            include=["object"]
        ).columns

        for col in string_cols:

            self.df[col] = (
                self.df[col]
                .astype(str)
                .str.strip()
                .str.lower()
            )

        return self.df

    # ======================================================
    # DATE FORMATTING
    # ======================================================

    def format_date_column(
        self,
        column,
        format_string="%Y-%m-%d"
    ):

        self.df[column] = pd.to_datetime(
            self.df[column],
            errors="coerce"
        )

        self.df[column] = self.df[column].dt.strftime(
            format_string
        )

        return self.df

    # ======================================================
    # FEATURE SELECTION
    # ======================================================

    def select_columns(self, columns):

        return self.df[columns]

    # ======================================================
    # EXPORT CLEANED DATASET
    # ======================================================

    def export_cleaned_dataset(
        self,
        output_path
    ):

        self.df.to_csv(
            output_path,
            index=False
        )

        print(
            f"Cleaned dataset saved to {output_path}"
        )