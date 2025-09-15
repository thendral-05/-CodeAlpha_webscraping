data visualization

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

# Sample dataset
data = {
    "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
    "Sales": [250, 300, 400, 350, 500, 600],
    "Profit": [50, 80, 100, 90, 120, 150]
}

df = pd.DataFrame(data)

# Line Plot (Sales Trend)
plt.figure(figsize=(8, 5))
sns.lineplot(x="Month", y="Sales", data=df, marker="o", label="Sales")
sns.lineplot(x="Month", y="Profit", data=df, marker="o", label="Profit")
plt.title("Monthly Sales & Profit Trend")
plt.xlabel("Month")
plt.ylabel("Value")
plt.legend()
plt.show()

# Bar Chart (Sales vs Profit)
plt.figure(figsize=(8, 5))
df.plot(x="Month", y=["Sales", "Profit"], kind="bar")
plt.title("Monthly Sales vs Profit")
plt.xlabel("Month")
plt.ylabel("Value")
plt.show()
