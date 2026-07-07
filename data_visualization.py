import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the sales data
sales_data = pd.read_csv("sales.csv")

# Display the dataset
print("Sales Dataset:")
print(sales_data)

# Set chart style
sns.set_style("whitegrid")

# Create a line chart
plt.figure(figsize=(8,5))
plt.plot(sales_data["Month"], sales_data["Sales"], marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.show()

# Create a bar chart
plt.figure(figsize=(8,5))
sns.barplot(x="Month", y="Sales", data=sales_data)
plt.title("Monthly Sales Comparison")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.show()