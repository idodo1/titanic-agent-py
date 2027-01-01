# Input file: titanic.csv
# Output file: third_class.csv

# Import pandas.
import pandas as pd

# Read the passenger data into a DataFrame.
df = pd.read_csv("titanic.csv")

# Keep passengers from third class.
df = df[df["Pclass"] == 3]

# Save the filtered data without the index.
df.to_csv("third_class.csv", index=False)
