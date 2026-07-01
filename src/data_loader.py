# ==========================================================
# Hands-on Exploratory Data Analysis (EDA) Portfolio
# Module: Data Loader
# Purpose:
# - Load CSV files
# - Load Excel files
# - Display dataset overview
# - Display dimensions
# - Display column information
# - Display data types
# ==========================================================

import pandas as pd


class DataLoader:

    def __init__(self):
        self.df = None

    # ------------------------------------------------------
    # Load Dataset
    # ------------------------------------------------------
    def load_dataset(self, file_path):

        if file_path.endswith(".csv"):
            self.df = pd.read_csv(file_path)

        elif file_path.endswith(".xlsx"):
            self.df = pd.read_excel(file_path)

        else:
            raise ValueError(
                "Unsupported file format. Use CSV or XLSX."
            )

        print("Dataset Loaded Successfully")
        return self.df

    # ------------------------------------------------------
    # Dataset Shape
    # ------------------------------------------------------
    def get_shape(self):

        rows, cols = self.df.shape

        return {
            "Rows": rows,
            "Columns": cols
        }

    # ------------------------------------------------------
    # Dataset Overview
    # ------------------------------------------------------
    def dataset_overview(self):

        return {
            "Shape": self.df.shape,
            "Columns": list(self.df.columns),
            "Data Types": self.df.dtypes
        }

    # ------------------------------------------------------
    # First 5 Rows
    # ------------------------------------------------------
    def head(self, n=5):

        return self.df.head(n)

    # ------------------------------------------------------
    # Last 5 Rows
    # ------------------------------------------------------
    def tail(self, n=5):

        return self.df.tail(n)

    # ------------------------------------------------------
    # Column Information
    # ------------------------------------------------------
    def column_info(self):

        info = pd.DataFrame({
            "Column": self.df.columns,
            "Data Type": self.df.dtypes.values,
            "Missing Values": self.df.isnull().sum().values,
            "Unique Values": self.df.nunique().values
        })

        return info

    # ------------------------------------------------------
    # Numerical Columns
    # ------------------------------------------------------
    def numerical_columns(self):

        return list(
            self.df.select_dtypes(
                include=["int64", "float64"]
            ).columns
        )

    # ------------------------------------------------------
    # Categorical Columns
    # ------------------------------------------------------
    def categorical_columns(self):

        return list(
            self.df.select_dtypes(
                include=["object", "category"]
            ).columns
        )

    # ------------------------------------------------------
    # Summary Statistics
    # ------------------------------------------------------
    def summary_statistics(self):

        return self.df.describe(include="all")

    # ------------------------------------------------------
    # Memory Usage
    # ------------------------------------------------------
    def memory_usage(self):

        memory = self.df.memory_usage(
            deep=True
        ).sum() / (1024 ** 2)

        return round(memory, 2)
