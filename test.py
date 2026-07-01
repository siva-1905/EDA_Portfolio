from src.data_loader import DataLoader
from src.report_generator import ReportGenerator

loader = DataLoader()

df = loader.load_dataset(
    "datasets/titanic.csv"
)

report = ReportGenerator(df)

report.generate_all_reports()