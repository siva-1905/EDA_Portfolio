# ==========================================================
# Hands-on Exploratory Data Analysis (EDA) Portfolio
# Main Application
# ==========================================================

from src.data_loader import DataLoader
from src.data_cleaning import DataCleaning
from src.feature_engineering import FeatureEngineering
from src.statistics_analysis import StatisticalAnalysis
from src.visualization import Visualization
from src.dashboard import Dashboard
from src.filtering import DataFilter
from src.report_generator import ReportGenerator


def run_eda(file_path):

    print("\nLoading Dataset...")

    loader = DataLoader()

    df = loader.load_dataset(file_path)

    print("\nDataset Loaded Successfully")

    # ======================================================
    # DATASET OVERVIEW
    # ======================================================

    print("\nDATASET OVERVIEW")

    print(loader.dataset_overview())

    print("\nDATASET SHAPE")

    print(loader.get_shape())

    # ======================================================
    # DATA CLEANING
    # ======================================================

    print("\nDATA CLEANING")

    cleaner = DataCleaning(df)

    print("\nMissing Value Report")

    print(
        cleaner.missing_value_report()
    )

    print(
        "\nDuplicate Records:",
        cleaner.duplicate_count()
    )

    cleaner.clean_string_columns()

    cleaner.fill_mode()

    cleaner.remove_duplicates()

    # ======================================================
    # FEATURE ENGINEERING
    # ======================================================

    print("\nFEATURE ENGINEERING")

    fe = FeatureEngineering(df)

    engineered_df = fe.get_dataframe()

    # ======================================================
    # STATISTICAL ANALYSIS
    # ======================================================

    print("\nSTATISTICAL ANALYSIS")

    stats = StatisticalAnalysis(
        engineered_df
    )

    print(
        stats.statistical_summary()
    )

    # ======================================================
    # DASHBOARD
    # ======================================================

    print("\nDASHBOARD")

    dashboard = Dashboard(
        engineered_df
    )

    print(
        dashboard.dashboard_summary()
    )

    # ======================================================
    # VISUALIZATIONS
    # ======================================================

    print("\nGENERATING VISUALIZATIONS")

    viz = Visualization(
        engineered_df
    )

    viz.generate_all_visualizations()

    # ======================================================
    # REPORT GENERATION
    # ======================================================

    print("\nGENERATING REPORTS")

    report = ReportGenerator(
        engineered_df
    )

    report.generate_all_reports()

    # ======================================================
    # EXPORT CLEANED DATASET
    # ======================================================

    cleaner.export_cleaned_dataset(
        "cleaned_datasets/cleaned_dataset.csv"
    )

    print(
        "\nEDA WORKFLOW COMPLETED SUCCESSFULLY"
    )


def display_menu():

    print("\n")
    print("=" * 60)
    print("Hands-on Exploratory Data Analysis Portfolio")
    print("=" * 60)

    print("\nPredefined Datasets")

    print("1. Student Performance Dataset")
    print("2. Sales Dataset")
    print("3. Employee Dataset")
    print("4. Customer Churn Dataset")
    print("5. House Price Dataset")
    print("6. Titanic Dataset")
    print("7. Iris Dataset")
    print("8. COVID-19 Dataset")
    print("9. Supermarket Sales Dataset")
    print("10. Netflix Movies Dataset")

    print("\n11. Upload Your Own Dataset")

    choice = input(
        "\nEnter Your Choice: "
    )

    dataset_map = {

        "1":
        "datasets/student_performance.csv",

        "2":
        "datasets/sales.csv",

        "3":
        "datasets/employee.csv",

        "4":
        "datasets/customer_churn.csv",

        "5":
        "datasets/house_price.csv",

        "6":
        "datasets/titanic.csv",

        "7":
        "datasets/iris.csv",

        "8":
        "datasets/covid19.csv",

        "9":
        "datasets/supermarket_sales.csv",

        "10":
        "datasets/netflix_movies.csv"
    }

    if choice in dataset_map:

        run_eda(
            dataset_map[choice]
        )

    elif choice == "11":

        file_path = input(
            "\nEnter CSV/XLSX File Path: "
        )

        run_eda(file_path)

    else:

        print(
            "\nInvalid Choice"
        )


if __name__ == "__main__":

    display_menu()