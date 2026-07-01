# ==========================================================
# Hands-on Exploratory Data Analysis (EDA) Portfolio
# Module: Statistical Analysis
# ==========================================================

import pandas as pd
import numpy as np


class StatisticalAnalysis:

    def __init__(self, df):
        self.df = df

        self.numeric_df = df.select_dtypes(
            include=np.number
        )

    # ======================================================
    # MEAN
    # ======================================================

    def mean(self):

        return self.numeric_df.mean()

    # ======================================================
    # MEDIAN
    # ======================================================

    def median(self):

        return self.numeric_df.median()

    # ======================================================
    # MODE
    # ======================================================

    def mode(self):

        return self.df.mode().iloc[0]

    # ======================================================
    # STANDARD DEVIATION
    # ======================================================

    def standard_deviation(self):

        return self.numeric_df.std()

    # ======================================================
    # VARIANCE
    # ======================================================

    def variance(self):

        return self.numeric_df.var()

    # ======================================================
    # MINIMUM VALUES
    # ======================================================

    def minimum(self):

        return self.numeric_df.min()

    # ======================================================
    # MAXIMUM VALUES
    # ======================================================

    def maximum(self):

        return self.numeric_df.max()

    # ======================================================
    # QUARTILES
    # ======================================================

    def quartiles(self):

        return self.numeric_df.quantile(
            [0.25, 0.50, 0.75]
        )

    # ======================================================
    # PERCENTILES
    # ======================================================

    def percentiles(self):

        return self.numeric_df.quantile(
            [0.10, 0.20, 0.30,
             0.40, 0.50, 0.60,
             0.70, 0.80, 0.90]
        )

    # ======================================================
    # CORRELATION MATRIX
    # ======================================================

    def correlation_matrix(self):

        return self.numeric_df.corr()

    # ======================================================
    # COVARIANCE MATRIX
    # ======================================================

    def covariance_matrix(self):

        return self.numeric_df.cov()

    # ======================================================
    # SKEWNESS
    # ======================================================

    def skewness(self):

        return self.numeric_df.skew()

    # ======================================================
    # KURTOSIS
    # ======================================================

    def kurtosis(self):

        return self.numeric_df.kurtosis()

    # ======================================================
    # COMPLETE STATISTICAL SUMMARY
    # ======================================================

    def statistical_summary(self):

        summary = pd.DataFrame()

        summary["Mean"] = self.mean()
        summary["Median"] = self.median()
        summary["Std Dev"] = self.standard_deviation()
        summary["Variance"] = self.variance()
        summary["Minimum"] = self.minimum()
        summary["Maximum"] = self.maximum()
        summary["Skewness"] = self.skewness()
        summary["Kurtosis"] = self.kurtosis()

        return summary

    # ======================================================
    # DATASET DESCRIBE
    # ======================================================

    def describe_dataset(self):

        return self.df.describe(
            include="all"
        )