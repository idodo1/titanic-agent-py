# Input file: third_class.csv
# Output file: survival.csv

# Import pandas.
import pandas as pd

# Read the third-class passenger data into a DataFrame.
df = pd.read_csv("third_class.csv")

# Calculate the mean survival rate for each sex.
survival_summary = df.groupby("Sex", as_index=False).agg(
    survival_rate=("Survived", "mean")
)

# Save the summary without the index.
survival_summary.to_csv("survival.csv", index=False)
