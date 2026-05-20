import os
import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------------
# Setup Paths
# -----------------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

data_path = os.path.join(
    BASE_DIR,
    "..",
    "data",
    "cleaned_jobs.csv"
)

charts_folder = os.path.join(
    BASE_DIR,
    "..",
    "reports",
    "charts"
)

os.makedirs(charts_folder, exist_ok=True)

# -----------------------------------
# Load Data
# -----------------------------------
df = pd.read_csv(data_path)

# -----------------------------------
# Count Authors
# -----------------------------------
author_counts = df["author"].value_counts()

# -----------------------------------
# Plot Graph
# -----------------------------------
author_counts.plot(kind="bar")

plt.title("Top Authors")

plt.xlabel("Author")

plt.ylabel("Number of Quotes")

plt.tight_layout()

# -----------------------------------
# Save Chart
# -----------------------------------
chart_path = os.path.join(
    charts_folder,
    "author_chart.png"
)

plt.savefig(chart_path)

plt.show()

print("\nChart generated successfully!")