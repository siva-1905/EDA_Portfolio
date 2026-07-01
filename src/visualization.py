# ==========================================================
# Hands-on Exploratory Data Analysis (EDA) Portfolio
# Module: Visualization
# ==========================================================

import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_style("whitegrid")


class Visualization:

    def __init__(self, df):

        self.df = df.copy()

        os.makedirs(
            "visualizations",
            exist_ok=True
        )

    # ======================================================
    # HELPER FUNCTIONS
    # ======================================================

    def suitable_categorical_columns(self):

        categorical_cols = list(
            self.df.select_dtypes(
                include=["object", "category"]
            ).columns
        )

        selected_columns = []

        for col in categorical_cols:

            unique_count = self.df[col].nunique()

            total_rows = len(self.df)

            unique_ratio = (
                unique_count / total_rows
            )

            if unique_count < 2:
                continue

            if unique_count > 15:
                continue

            if unique_ratio > 0.80:
                continue

            selected_columns.append(col)

        return selected_columns

    def suitable_numeric_columns(self):

        numeric_cols = list(
            self.df.select_dtypes(
                include="number"
            ).columns
        )

        selected_columns = []

        for col in numeric_cols:

            if self.df[col].nunique() > 5:
                selected_columns.append(col)

        return selected_columns

    # ======================================================
    # BAR CHART
    # ======================================================

    def bar_chart(self, column):

        plt.figure(figsize=(8, 5))

        self.df[column].value_counts().plot(
            kind="bar"
        )

        plt.title(f"Bar Chart - {column}")
        plt.xlabel(column)
        plt.ylabel("Count")

        plt.tight_layout()

        plt.savefig(
            f"visualizations/bar_{column}.png"
        )

        plt.close()

    # ======================================================
    # LINE CHART
    # ======================================================

    def line_chart(
        self,
        x_column,
        y_column
    ):

        plt.figure(figsize=(8, 5))

        plt.plot(
            self.df[x_column],
            self.df[y_column]
        )

        plt.title(
            f"{y_column} vs {x_column}"
        )

        plt.xlabel(x_column)
        plt.ylabel(y_column)

        plt.tight_layout()

        plt.savefig(
            f"visualizations/line_{x_column}_{y_column}.png"
        )

        plt.close()

    # ======================================================
    # PIE CHART
    # ======================================================

    def pie_chart(self, column):

        plt.figure(figsize=(7, 7))

        self.df[column].value_counts().plot(
            kind="pie",
            autopct="%1.1f%%"
        )

        plt.ylabel("")

        plt.title(
            f"Pie Chart - {column}"
        )

        plt.tight_layout()

        plt.savefig(
            f"visualizations/pie_{column}.png"
        )

        plt.close()

    # ======================================================
    # HISTOGRAM
    # ======================================================

    def histogram(self, column):

        plt.figure(figsize=(8, 5))

        sns.histplot(
            self.df[column].dropna(),
            kde=True
        )

        plt.title(
            f"Histogram - {column}"
        )

        plt.tight_layout()

        plt.savefig(
            f"visualizations/histogram_{column}.png"
        )

        plt.close()

    # ======================================================
    # BOX PLOT
    # ======================================================

    def box_plot(self, column):

        plt.figure(figsize=(8, 5))

        sns.boxplot(
            x=self.df[column]
        )

        plt.title(
            f"Box Plot - {column}"
        )

        plt.tight_layout()

        plt.savefig(
            f"visualizations/box_{column}.png"
        )

        plt.close()

    # ======================================================
    # SCATTER PLOT
    # ======================================================

    def scatter_plot(
        self,
        x_column,
        y_column
    ):

        plt.figure(figsize=(8, 5))

        sns.scatterplot(
            x=self.df[x_column],
            y=self.df[y_column]
        )

        plt.title(
            f"{x_column} vs {y_column}"
        )

        plt.tight_layout()

        plt.savefig(
            f"visualizations/scatter_{x_column}_{y_column}.png"
        )

        plt.close()

    # ======================================================
    # HEATMAP
    # ======================================================

    def heatmap(self):

        numeric_df = self.df.select_dtypes(
            include="number"
        )

        if len(numeric_df.columns) < 2:
            return

        plt.figure(figsize=(12, 8))

        sns.heatmap(
            numeric_df.corr(),
            cmap="coolwarm",
            annot=False
        )

        plt.title(
            "Correlation Heatmap"
        )

        plt.tight_layout()

        plt.savefig(
            "visualizations/heatmap.png"
        )

        plt.close()

    # ======================================================
    # PAIR PLOT
    # ======================================================

    def pair_plot(self):

        numeric_df = self.df.select_dtypes(
            include="number"
        )

        if len(numeric_df.columns) < 2:
            return

        pair_df = numeric_df.iloc[:, :5]

        sns.pairplot(pair_df)

        plt.savefig(
            "visualizations/pairplot.png"
        )

        plt.close()

    # ======================================================
    # COUNT PLOT
    # ======================================================

    def count_plot(self, column):

        plt.figure(figsize=(8, 5))

        sns.countplot(
            x=self.df[column]
        )

        plt.title(
            f"Count Plot - {column}"
        )

        plt.xticks(rotation=45)

        plt.tight_layout()

        plt.savefig(
            f"visualizations/count_{column}.png"
        )

        plt.close()

    # ======================================================
    # VIOLIN PLOT
    # ======================================================

    def violin_plot(self, column):

        plt.figure(figsize=(8, 5))

        sns.violinplot(
            x=self.df[column]
        )

        plt.title(
            f"Violin Plot - {column}"
        )

        plt.tight_layout()

        plt.savefig(
            f"visualizations/violin_{column}.png"
        )

        plt.close()

    # ======================================================
    # DENSITY PLOT
    # ======================================================

    def density_plot(self, column):

        plt.figure(figsize=(8, 5))

        sns.kdeplot(
            self.df[column].dropna(),
            fill=True
        )

        plt.title(
            f"Density Plot - {column}"
        )

        plt.tight_layout()

        plt.savefig(
            f"visualizations/density_{column}.png"
        )

        plt.close()

    # ======================================================
    # CORRELATION MATRIX VISUALIZATION
    # ======================================================

    def correlation_matrix_visualization(self):

        numeric_df = self.df.select_dtypes(
            include="number"
        )

        if len(numeric_df.columns) < 2:
            return

        plt.figure(figsize=(12, 8))

        sns.heatmap(
            numeric_df.corr(),
            cmap="viridis",
            annot=False
        )

        plt.title(
            "Correlation Matrix Visualization"
        )

        plt.tight_layout()

        plt.savefig(
            "visualizations/correlation_matrix.png"
        )

        plt.close()

    # ======================================================
    # GENERATE ALL VISUALIZATIONS
    # ======================================================

    def generate_all_visualizations(self):

        numeric_columns = (
            self.suitable_numeric_columns()
        )

        categorical_columns = (
            self.suitable_categorical_columns()
        )

        # Numerical Charts

        for col in numeric_columns[:3]:

            self.histogram(col)

            self.box_plot(col)

            self.density_plot(col)

            self.violin_plot(col)

        # Categorical Charts

        for col in categorical_columns:

            self.bar_chart(col)

            self.count_plot(col)

            self.pie_chart(col)

        # Relationship Charts

        if len(numeric_columns) >= 2:

            self.scatter_plot(
                numeric_columns[0],
                numeric_columns[1]
            )

            self.line_chart(
                numeric_columns[0],
                numeric_columns[1]
            )

        # Matrix Charts

        self.heatmap()

        self.correlation_matrix_visualization()

        self.pair_plot()

        print(
            "All visualizations generated successfully."
        )