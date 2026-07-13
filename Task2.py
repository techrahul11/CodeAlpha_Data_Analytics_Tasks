import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Generate mock data
np.random.seed(24)
data = {
    'Age': np.random.randint(18, 65, size=200),
    'Annual_Income_k': np.random.randint(30, 120, size=200),
    'Spending_Score': np.random.randint(1, 100, size=200),
    'Membership_Years': np.random.randint(1, 10, size=200)
}
df = pd.DataFrame(data)

# Set up the plotting grid
plt.figure(figsize=(15, 5))

# Plot 1: Histogram - Distribution of Annual Income
plt.subplot(1, 3, 1)
plt.hist(df['Annual_Income_k'], bins=15, color='skyblue', edgecolor='black')
plt.title('Distribution of Annual Income')
plt.xlabel('Income ($k)')
plt.ylabel('Frequency')

# Plot 2: Scatter Plot - Income vs Spending Score
plt.subplot(1, 3, 2)
sns.scatterplot(x='Annual_Income_k', y='Spending_Score', data=df, color='coral')
plt.title('Income vs. Spending Score')
plt.xlabel('Annual Income ($k)')
plt.ylabel('Spending Score (1-100)')

# Plot 3: Heatmap - Correlation Matrix
plt.subplot(1, 3, 3)
sns.heatmap(df.corr(), annot=True, cmap='coolwarm', fmt=".2f", cbar=False)
plt.title('Feature Correlation Matrix')

plt.tight_layout()
plt.show()