import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# read csv file
df = pd.read_csv("C:/Users/waghb/Downloads/ATL/ATL1/data.csv")

print(df)

# Bar Chart
df.plot(x="Month", y="Sales", kind="bar")
plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.show()

# Line Plot
plt.plot(df["Month"], df["Revenue"], marker="o")
plt.title("Monthly Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.show()

# Scatter Plot
plt.scatter(df["Sales"], df["Profit"])
plt.title("Sales vs Profit")
plt.xlabel("Sales")
plt.ylabel("Profit")
plt.show()

# Histogram
plt.hist(df["Profit"])
plt.title("Profit Distribution")
plt.xlabel("Profit")
plt.ylabel("Frequency")
plt.show()

# Heatmap
sns.heatmap(df[["Sales", "Revenue", "Profit"]].corr(), annot=True)
plt.title("Correlation Heatmap")
plt.show()