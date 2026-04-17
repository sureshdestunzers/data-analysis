import matplotlib.pyplot as plt
import numpy as np

# Dataset 1: Monthly Sales Data
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul" , "Aug"]
sales = [150, -200, 250, 200, 350, -400, -500, 500]

# Dataset 2: Product Revenue Comparison
products = ["A", "B", "C", "D"]
revenues = [5000, 7000, 6000, 8000]

# Dataset 3: Experiment Data (X vs Y relationship)
x = np.linspace(0, 10, 10)
y = np.sin(x) + np.random.normal(0, 0.2, 10)  # noisy sine wave


# --- CHART 1: Line Plot (Sales Over Time) ---
plt.figure(figsize=(8, 5))
plt.plot(months, sales, marker='o', linestyle='-', linewidth=2)
plt.title("Monthly Sales Growth")
plt.xlabel("Month")
plt.ylabel("Sales ($)")
plt.grid(True)
#plt.show()


# --- CHART 2: Bar Chart (Product Revenue Comparison) ---
plt.figure(figsize=(8, 5))
plt.bar(months, sales)
plt.title("Product Revenue Comparison")
plt.xlabel("Products")
plt.ylabel("Revenue ($)")
#plt.show()

# --- CHART 3: Scatter Plot (Experiment Data) ---
plt.figure(figsize=(8, 5))
plt.scatter(x, y, color='orange', edgecolors='blue')
plt.title("Experiment Data: X vs Y")
plt.xlabel("X values")
plt.ylabel("Y values")
plt.show()