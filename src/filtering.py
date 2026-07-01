# ==========================================================
# Hands-on Exploratory Data Analysis (EDA) Portfolio
# Module: Filtering
# ==========================================================

import pandas as pd
import numpy as np


class DataFilter:

    def __init__(self, df):

        self.df = df

    # ======================================================
    # FILTER BY COLUMN NAME
    # ======================================================

    def filter_column(self, column_name):

        if column_name not in self.df.columns:
            raise ValueError(
                f"{column_name} not found."
            )

        return self.df[[column_name]]

    # ======================================================
    # FILTER BY DATA TYPE
    # ======================================================

    def filter_by_dtype(
        self,
        dtype_name
    ):

        return self.df.select_dtypes(
            include=[dtype_name]
        )

    # ======================================================
    # FILTER NUMERICAL RANGE
    # ======================================================

    def filter_numeric_range(
        self,
        column,
        min_value,
        max_value
    ):

        return self.df[
            (self.df[column] >= min_value)
            &
            (self.df[column] <= max_value)
        ]

    # ======================================================
    # FILTER DATE RANGE
    # ======================================================

    def filter_date_range(
        self,
        column,
        start_date,
        end_date
    ):

        temp_df = self.df.copy()

        temp_df[column] = pd.to_datetime(
            temp_df[column],
            errors="coerce"
        )

        return temp_df[
            (temp_df[column] >= start_date)
            &
            (temp_df[column] <= end_date)
        ]

    # ======================================================
    # FILTER CATEGORY VALUES
    # ======================================================

    def filter_category(
        self,
        column,
        category
    ):

        return self.df[
            self.df[column] == category
        ]

    # ======================================================
    # FILTER MISSING VALUES
    # ======================================================

    def filter_missing_values(self):

        return self.df[
            self.df.isnull().any(axis=1)
        ]

    # ======================================================
    # FILTER DUPLICATE RECORDS
    # ======================================================

    def filter_duplicates(self):

        return self.df[
            self.df.duplicated()
        ]

    # ======================================================
    # SEARCH COLUMN NAME
    # ======================================================

    def search_columns(
        self,
        keyword
    ):

        matching_columns = [
            col
            for col in self.df.columns
            if keyword.lower()
            in col.lower()
        ]

        return matching_columns

    # ======================================================
    # GET NUMERICAL COLUMNS
    # ======================================================

    def numerical_columns(self):

        return list(
            self.df.select_dtypes(
                include=np.number
            ).columns
        )

    # ======================================================
    # GET CATEGORICAL COLUMNS
    # ======================================================

    def categorical_columns(self):

        return list(
            self.df.select_dtypes(
                exclude=np.number
            ).columns
        )

    # ======================================================
    # FILTER MULTIPLE CONDITIONS
    # ======================================================

    def multiple_conditions(
        self,
        conditions
    ):

        filtered_df = self.df.copy()

        for column, value in conditions.items():

            filtered_df = filtered_df[
                filtered_df[column] == value
            ]

        return filtered_df