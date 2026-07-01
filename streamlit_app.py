from src.statistics_analysis import StatisticalAnalysis
import streamlit as st
import pandas as pd
import os
import matplotlib.pyplot as plt
import seaborn as sns
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import (
    getSampleStyleSheet
)

from io import BytesIO
st.set_page_config(
    page_title="EDA Portfolio",
    page_icon="📊",
    layout="wide"
)
def generate_pdf_report(
    df,
    quality_score,
    numeric_columns,
    categorical_columns
):

    buffer = BytesIO()

    doc = SimpleDocTemplate(buffer)

    styles = getSampleStyleSheet()

    elements = []

    elements.append(
        Paragraph(
            "Hands-on Exploratory Data Analysis Report",
            styles["Title"]
        )
    )

    elements.append(Spacer(1, 12))

    report_text = f"""
    <b>Total Records:</b> {len(df)}<br/>
    <b>Total Columns:</b> {len(df.columns)}<br/>
    <b>Missing Values:</b> {df.isnull().sum().sum()}<br/>
    <b>Duplicate Records:</b> {df.duplicated().sum()}<br/>
    <b>Numerical Features:</b> {len(numeric_columns)}<br/>
    <b>Categorical Features:</b> {len(categorical_columns)}<br/>
    <b>Data Quality Score:</b> {round(quality_score,2)}%
    """

    elements.append(
        Paragraph(
            report_text,
            styles["BodyText"]
        )
    )

    elements.append(Spacer(1, 12))

    elements.append(
        Paragraph(
            "EDA Summary",
            styles["Heading2"]
        )
    )

    elements.append(
        Paragraph(
            """
            The dataset was successfully loaded,
            analyzed, cleaned, and visualized.

            Missing values and duplicate records
            were identified and handled.

            Statistical analysis and correlation
            analysis were performed.

            The dataset is ready for Machine
            Learning preprocessing.
            """,
            styles["BodyText"]
        )
    )

    doc.build(elements)

    pdf = buffer.getvalue()

    buffer.close()

    return pdf

st.title("📊 Hands-on Exploratory Data Analysis (EDA) Portfolio")

st.markdown("""
This application demonstrates the complete EDA workflow:

- Dataset Import
- Data Cleaning
- Feature Engineering
- Statistical Analysis
- Visualization
- Dashboard Generation
- Report Generation
- Export Cleaned Dataset
""")
# ==========================================
# SIDEBAR
# ==========================================

st.sidebar.header("Dataset Selection")

dataset_options = {
    "Student Performance": "datasets/student_performance.csv",
    "Sales": "datasets/sales.csv",
    "Employee": "datasets/employee.csv",
    "Customer Churn": "datasets/customer_churn.csv",
    "House Price": "datasets/house_price.csv",
    "Titanic": "datasets/titanic.csv",
    "Iris": "datasets/iris.csv",
    "COVID-19": "datasets/covid19.csv",
    "Supermarket Sales": "datasets/supermarket_sales.csv",
    "Netflix Movies": "datasets/netflix_movies.csv"
}

selected_dataset = st.sidebar.selectbox(
    "Choose Dataset",
    list(dataset_options.keys())
)

uploaded_file = st.sidebar.file_uploader(
    "Or Upload CSV/XLSX",
    type=["csv", "xlsx"]
)
# ==========================================
# LOAD DATASET
# ==========================================

df = None

try:

    if uploaded_file is not None:

        if uploaded_file.name.endswith(".csv"):

            df = pd.read_csv(uploaded_file)

        elif uploaded_file.name.endswith(".xlsx"):

            df = pd.read_excel(uploaded_file)

    else:

        dataset_path = dataset_options[
            selected_dataset
        ]

        df = pd.read_csv(dataset_path)

except Exception as e:

    st.error(f"Error Loading Dataset: {e}")
if df is not None:

    st.subheader("Dataset Preview")

    st.dataframe(df.head())

    st.success(
        f"Dataset Loaded Successfully ({df.shape[0]} rows, {df.shape[1]} columns)"
    )
# ==========================================
# DASHBOARD METRICS
# ==========================================

st.subheader("📈 Dashboard Overview")

total_records = df.shape[0]
total_columns = df.shape[1]

missing_values = df.isnull().sum().sum()

duplicate_records = df.duplicated().sum()

numerical_features = len(
    df.select_dtypes(include="number").columns
)

categorical_features = len(
    df.select_dtypes(
        include=["object", "category"]
    ).columns
)

# Data Quality Score

quality_score = (
    (
        total_records * total_columns
        - missing_values
        - duplicate_records
    )
    /
    (total_records * total_columns)
) * 100

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Total Records",
        total_records
    )

with col2:
    st.metric(
        "Total Columns",
        total_columns
    )

with col3:
    st.metric(
        "Missing Values",
        missing_values
    )

col4, col5, col6 = st.columns(3)

with col4:
    st.metric(
        "Duplicate Records",
        duplicate_records
    )

with col5:
    st.metric(
        "Numerical Features",
        numerical_features
    )

with col6:
    st.metric(
        "Categorical Features",
        categorical_features
    )

st.metric(
    "Data Quality Score (%)",
    round(quality_score, 2)
)
# ==========================================
# DATASET INFORMATION
# ==========================================

st.subheader("📋 Dataset Information")

info_df = pd.DataFrame({
    "Column": df.columns,
    "Data Type": df.dtypes.astype(str),
    "Missing Values": df.isnull().sum().values
})

st.dataframe(info_df)
# ==========================================
# SUMMARY STATISTICS
# ==========================================

st.subheader("📊 Summary Statistics")

st.dataframe(
    df.describe(include="all")
)
# ==========================================
# DATA CLEANING
# ==========================================

st.header("🧹 Data Cleaning")
st.subheader("Missing Value Detection")

missing_df = pd.DataFrame({
    "Column": df.columns,
    "Missing Values": df.isnull().sum().values
})

missing_only = missing_df[
    missing_df["Missing Values"] > 0
]

if len(missing_only) > 0:

    st.dataframe(missing_only)

else:

    st.success(
        "No Missing Values Found"
    )
if st.button("Handle Missing Values"):

    cleaned_df = df.copy()

    for column in cleaned_df.columns:

        # Numeric columns
        if pd.api.types.is_numeric_dtype(
            cleaned_df[column]
        ):

            cleaned_df[column] = (
                cleaned_df[column]
                .fillna(
                    cleaned_df[column].median()
                )
            )

        # Text/Categorical columns
        else:

            mode_value = (
                cleaned_df[column]
                .mode()
            )

            if not mode_value.empty:

                cleaned_df[column] = (
                    cleaned_df[column]
                    .fillna(
                        mode_value.iloc[0]
                    )
                )

    df = cleaned_df

    st.success(
        "Missing Values Handled Successfully"
    )
st.subheader("Duplicate Records")

duplicate_count = df.duplicated().sum()

st.write(
    f"Duplicate Records Found: {duplicate_count}"
)
if st.button("Remove Duplicates"):

    before_rows = len(df)

    df = df.drop_duplicates()

    removed_rows = (
        before_rows - len(df)
    )

    st.success(
        f"{removed_rows} Duplicate Records Removed"
    )
st.subheader("Outlier Detection")
numeric_columns = list(
    df.select_dtypes(
        include="number"
    ).columns
)
if len(numeric_columns) > 0:

    selected_column = st.selectbox(
        "Select Numeric Column",
        numeric_columns
    )

    Q1 = (
        df[selected_column]
        .quantile(0.25)
    )

    Q3 = (
        df[selected_column]
        .quantile(0.75)
    )

    IQR = Q3 - Q1

    lower_bound = (
        Q1 - 1.5 * IQR
    )

    upper_bound = (
        Q3 + 1.5 * IQR
    )

    outliers = df[
        (
            df[selected_column]
            < lower_bound
        )
        |
        (
            df[selected_column]
            > upper_bound
        )
    ]

    st.write(
        f"Outliers Found: {len(outliers)}"
    )

    st.dataframe(
        outliers.head(20)
    )
st.subheader("Cleaning Summary")

summary_df = pd.DataFrame({

    "Metric": [
        "Missing Values",
        "Duplicate Records",
        "Outliers Detected"
    ],

    "Value": [
        df.isnull().sum().sum(),
        df.duplicated().sum(),
        len(outliers)
        if len(numeric_columns) > 0
        else 0
    ]
})

st.dataframe(summary_df)
# ==========================================
# STATISTICAL ANALYSIS
# ==========================================

st.header("📊 Statistical Analysis")
stats = StatisticalAnalysis(df)
st.subheader("Statistical Summary")

summary_df = stats.statistical_summary()

st.dataframe(summary_df)
st.subheader("Correlation Matrix")

correlation_matrix = (
    stats.numeric_df.corr()
)

st.dataframe(
    correlation_matrix
)
st.subheader("Covariance Matrix")

covariance_matrix = (
    stats.numeric_df.cov()
)

st.dataframe(
    covariance_matrix
)
st.subheader("Quartiles")

quartiles = (
    stats.numeric_df
    .quantile([0.25, 0.50, 0.75])
)

st.dataframe(quartiles)
st.subheader("Percentiles")

percentiles = (
    stats.numeric_df
    .quantile(
        [0.10, 0.25, 0.50, 0.75, 0.90]
    )
)

st.dataframe(percentiles)
# ==========================================
# VISUALIZATION SECTION
# ==========================================

st.header("📈 Data Visualizations")
numeric_columns = list(
    df.select_dtypes(include="number").columns
)

categorical_columns = list(
    df.select_dtypes(
        include=["object", "category"]
    ).columns
)
tab1, tab2, tab3, tab4 = st.tabs([
    "Distribution",
    "Relationship",
    "Categorical",
    "Correlation"
])
with tab1:

    st.subheader("Distribution Charts")

    if len(numeric_columns) > 0:

        selected_col = st.selectbox(
            "Select Numeric Column",
            numeric_columns,
            key="histogram"
        )

        fig, ax = plt.subplots(figsize=(8,4))

        sns.histplot(
            df[selected_col],
            kde=True,
            ax=ax
        )

        ax.set_title(
            f"Histogram - {selected_col}"
        )

        st.pyplot(fig)
        fig, ax = plt.subplots(figsize=(8,4))

    sns.kdeplot(
        df[selected_col],
        fill=True,
        ax=ax
    )

    ax.set_title(
        f"Density Plot - {selected_col}"
    )

    st.pyplot(fig)
with tab2:

    st.subheader("Relationship Analysis")

    if len(numeric_columns) >= 2:

        x_col = st.selectbox(
            "X Axis",
            numeric_columns,
            key="scatter_x"
        )

        y_col = st.selectbox(
            "Y Axis",
            numeric_columns,
            key="scatter_y"
        )

        fig, ax = plt.subplots(figsize=(8,5))

        sns.scatterplot(
            data=df,
            x=x_col,
            y=y_col,
            ax=ax
        )

        st.pyplot(fig)
        fig, ax = plt.subplots(figsize=(8,5))

        ax.plot(
            df[x_col],
            df[y_col]
        )

        ax.set_title(
            f"{y_col} vs {x_col}"
        )

        st.pyplot(fig)
with tab3:

    st.subheader("Categorical Analysis")

    if len(categorical_columns) > 0:

        cat_col = st.selectbox(
            "Categorical Column",
            categorical_columns,
            key="category"
        )
        fig, ax = plt.subplots(figsize=(10,4))

        sns.countplot(
            data=df,
            x=cat_col,
            ax=ax
        )

        plt.xticks(rotation=45)

        st.pyplot(fig)
        pie_data = (
            df[cat_col]
            .value_counts()
            .head(10)
        )

        fig, ax = plt.subplots()

        ax.pie(
            pie_data.values,
            labels=pie_data.index,
            autopct="%1.1f%%"
        )

        ax.set_title(
            f"{cat_col} Distribution"
        )

        st.pyplot(fig)
        fig, ax = plt.subplots(figsize=(10,4))

        pie_data.plot(
            kind="bar",
            ax=ax
        )

        ax.set_title(
            f"{cat_col} Count"
        )

        st.pyplot(fig)
with tab4:

    st.subheader("Correlation Heatmap")
    if len(numeric_columns) > 1:

        fig, ax = plt.subplots(
            figsize=(10,6)
        )

        sns.heatmap(
            df[numeric_columns].corr(),
            annot=True,
            cmap="coolwarm",
            ax=ax
        )

        st.pyplot(fig)
    st.subheader("Pair Plot")

    if len(numeric_columns) >= 2:

        pair_df = df[
            numeric_columns[:4]
        ]

        pairplot = sns.pairplot(
            pair_df
        )

        st.pyplot(pairplot.figure)
    st.subheader("Violin Plot")

    if len(numeric_columns) > 0:

        violin_col = st.selectbox(
            "Select Column",
            numeric_columns,
            key="violin"
        )

        fig, ax = plt.subplots(
            figsize=(8,4)
        )

        sns.violinplot(
            y=df[violin_col],
            ax=ax
        )

        st.pyplot(fig)
# ==========================================
# SEARCH & FILTERING
# ==========================================

st.header("🔍 Search & Filtering")
filter_column = st.selectbox(
    "Select Column to Filter",
    df.columns
)
if pd.api.types.is_numeric_dtype(
    df[filter_column]
):

    min_val = float(
        df[filter_column].min()
    )

    max_val = float(
        df[filter_column].max()
    )

    selected_range = st.slider(
        "Select Range",
        min_val,
        max_val,
        (min_val, max_val)
    )

    filtered_df = df[
        (
            df[filter_column]
            >= selected_range[0]
        )
        &
        (
            df[filter_column]
            <= selected_range[1]
        )
    ]
else:

    values = sorted(
        df[filter_column]
        .dropna()
        .unique()
    )

    selected_values = st.multiselect(
        "Select Categories",
        values,
        default=values
    )

    filtered_df = df[
        df[filter_column]
        .isin(selected_values)
    ]
st.subheader("Filtered Dataset")

st.dataframe(filtered_df)

st.write(
    f"Filtered Records: {len(filtered_df)}"
)
# ==========================================
# EXPORT CLEANED DATASET
# ==========================================

st.header("📤 Export Cleaned Dataset")
csv_data = df.to_csv(
    index=False
).encode("utf-8")

st.download_button(
    label="Download Cleaned CSV",
    data=csv_data,
    file_name="cleaned_dataset.csv",
    mime="text/csv"
)
# ==========================================
# REPORTS
# ==========================================

st.header("📑 Reports")
missing_report = pd.DataFrame({

    "Column":
    df.columns,

    "Missing Values":
    df.isnull().sum().values
})
st.subheader(
    "Missing Value Report"
)

st.dataframe(
    missing_report
)
duplicate_report = pd.DataFrame({

    "Metric":
    ["Duplicate Records"],

    "Count":
    [df.duplicated().sum()]
})
st.subheader(
    "Duplicate Report"
)

st.dataframe(
    duplicate_report
)
st.subheader(
    "Statistical Summary Report"
)

st.dataframe(
    summary_df
)
st.subheader(
    "Correlation Report"
)

st.dataframe(
    correlation_matrix
)
st.subheader(
    "Final EDA Report"
)

eda_report = f"""
EDA PORTFOLIO REPORT

Total Records:
{len(df)}

Total Columns:
{len(df.columns)}

Missing Values:
{df.isnull().sum().sum()}

Duplicate Records:
{df.duplicated().sum()}

Numerical Features:
{len(numeric_columns)}

Categorical Features:
{len(categorical_columns)}

Data Quality Score:
{round(quality_score,2)}%
"""
st.text_area(
    "EDA Report",
    eda_report,
    height=250
)
pdf_report = generate_pdf_report(
    df,
    quality_score,
    numeric_columns,
    categorical_columns
)

st.download_button(
    label="📄 Download PDF Report",
    data=pdf_report,
    file_name="EDA_Report.pdf",
    mime="application/pdf"
)
