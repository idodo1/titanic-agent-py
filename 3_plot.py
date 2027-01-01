# Input file: survival.csv
# Output file: survival.png

# Import pandas and matplotlib.
import pandas as pd
import matplotlib.pyplot as plt

# Read the survival rates into a DataFrame.
df = pd.read_csv("survival.csv")

# Create a bar chart with sex on the x-axis and survival rate on the y-axis.
df.plot(x="Sex", y="survival_rate", kind="bar")

# Set the y-axis range, chart title, and axis labels.
plt.ylim(0, 1)
plt.title("Survival by sex in third class")
plt.xlabel("Sex")
plt.ylabel("Survival rate")

# Save the chart as a high-resolution image.
plt.savefig("survival.png", dpi=300)
