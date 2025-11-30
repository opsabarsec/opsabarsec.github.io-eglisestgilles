import pandas as pd
from datetime import datetime
from pathlib import Path

# Read the annonce text
annonce_file = Path("annonce.txt")
with open(annonce_file, "r", encoding="utf-8") as f:
    annonce_text = f.read().strip()

# CSV file path
csv_file = Path("parish_news.csv")

# Create new row with timestamp and annonce
new_row = pd.DataFrame({
    "timestamp": [datetime.now()],
    "annonce": [annonce_text]
})

# Check if CSV exists and has content
if csv_file.exists() and csv_file.stat().st_size > 0:
    # Read existing CSV and append
    df = pd.read_csv(csv_file)
    df = pd.concat([df, new_row], ignore_index=True)
else:
    # Create new DataFrame
    df = new_row

# Save to CSV
df.to_csv(csv_file, index=False)

print(f"Added announcement to {csv_file}")
print(f"Timestamp: {new_row['timestamp'].iloc[0]}")
print(f"Annonce: {annonce_text}")
