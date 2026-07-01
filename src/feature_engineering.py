# ==========================================================
# Hands-on Exploratory Data Analysis (EDA) Portfolio
# Module: Feature Engineering
# ==========================================================

import pandas as pd
import numpy as np


class FeatureEngineering:

    def __init__(self, df):
        self.df = df

    # ======================================================
    # FEATURE SELECTION
    # ======================================================

    def select_features(self, columns):

        return self.df[columns]

    # ======================================================
    # DROP FEATURES
    # ======================================================

    def drop_features(self, columns):

        self.df = self.df.drop(
            columns=columns,
            errors="ignore"
        )

        return self.df

    # ======================================================
    # CREATE AGE GROUPS
    # ======================================================

    def create_age_groups(
        self,
        column="Age"
    ):

        if column not in self.df.columns:
            return self.df

        bins = [0, 18, 35, 50, 65, 100]

        labels = [
            "Child",
            "Young Adult",
            "Adult",
            "Middle Age",
            "Senior"
        ]

        self.df["Age_Group"] = pd.cut(
            self.df[column],
            bins=bins,
            labels=labels
        )

        return self.df

    # ======================================================
    # CREATE CATEGORICAL BINS
    # ======================================================

    def create_bins(
        self,
        column,
        bins,
        labels
    ):

        self.df[f"{column}_Category"] = pd.cut(
            self.df[column],
            bins=bins,
            labels=labels
        )

        return self.df

    # ======================================================
    # LOG TRANSFORMATION
    # ======================================================

    def log_transform(
        self,
        column
    ):

        if column in self.df.columns:

            self.df[f"{column}_log"] = np.log1p(
                self.df[column]
            )

        return self.df

    # ======================================================
    # MIN-MAX NORMALIZATION
    # ======================================================

    def min_max_scaling(
        self,
        column
    ):

        if column in self.df.columns:

            minimum = self.df[column].min()
            maximum = self.df[column].max()

            self.df[f"{column}_scaled"] = (
                (self.df[column] - minimum)
                /
                (maximum - minimum)
            )

        return self.df

    # ======================================================
    # STANDARDIZATION
    # ======================================================

    def standardize_column(
        self,
        column
    ):

        if column in self.df.columns:

            mean = self.df[column].mean()
            std = self.df[column].std()

            self.df[f"{column}_standardized"] = (
                (self.df[column] - mean)
                / std
            )

        return self.df

    # ======================================================
    # DATE FEATURES
    # ======================================================

    def extract_date_features(
        self,
        column
    ):

        if column not in self.df.columns:
            return self.df

        self.df[column] = pd.to_datetime(
            self.df[column],
            errors="coerce"
        )

        self.df[f"{column}_Year"] = (
            self.df[column].dt.year
        )

        self.df[f"{column}_Month"] = (
            self.df[column].dt.month
        )

        self.df[f"{column}_Day"] = (
            self.df[column].dt.day
        )

        self.df[f"{column}_Weekday"] = (
            self.df[column].dt.day_name()
        )

        return self.df

    # ======================================================
    # ENCODE CATEGORICAL VARIABLES
    # ======================================================

    def label_encode(
        self,
        column
    ):

        if column not in self.df.columns:
            return self.df

        self.df[column] = (
            self.df[column]
            .astype("category")
            .cat.codes
        )

        return self.df

    # ======================================================
    # ONE HOT ENCODING
    # ======================================================

    def one_hot_encode(
        self,
        columns
    ):

        self.df = pd.get_dummies(
            self.df,
            columns=columns,
            drop_first=True
        )

        return self.df

    # ======================================================
    # INTERACTION FEATURE
    # ======================================================

    def create_interaction_feature(
        self,
        col1,
        col2,
        new_column
    ):

        if (
            col1 in self.df.columns
            and
            col2 in self.df.columns
        ):

            self.df[new_column] = (
                self.df[col1]
                *
                self.df[col2]
            )

        return self.df

    # ======================================================
    # RETURN DATAFRAME
    # ======================================================

    def get_dataframe(self):

        return self.df