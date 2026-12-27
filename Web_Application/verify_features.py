
from pathlib import Path
import pandas as pd

project_dir = Path(__file__).resolve().parent.parent

source = project_dir / "Power bi" / "powerbi_dashboard_data.csv"
output = Path(__file__).resolve().parent / "model_input_test_sample_with_ids.csv"

features = [
    "jan_unique_songs",
    "feb_unique_songs",
    "decline_percentage",
    "adjusted_decline_percentage",
    "baseline_status_v2",
    "jan_active_rate",
    "feb_active_rate",
    "active_rate_change",
    "song_count_change",
    "jan_daily_hours",
    "feb_daily_hours",
    "daily_hours_change",
    "consistent_decline_flag"
]

columns = ["msno", "is_churn"] + features

df = pd.read_csv(source, usecols=columns, low_memory=False)

sample = df.sample(n=50000, random_state=42)
sample.to_csv(output, index=False)

print("SAMPLE CREATED")
print("Rows:", len(sample))
print("Columns:", len(sample.columns))
print("Customer IDs available:", sample["msno"].notna().all())
print("Actual churn labels available:", sample["is_churn"].notna().all())
print("Saved to:", output)
