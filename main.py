import math 
import matplotlib.pyplot as plt


# Sample data (hours studied vs pass/fail)
x_data = [1, 2, 3, 4, 5, 6, 7, 8,]
y_data = [0, 0, 0, 0, 1, 1, 1, 1]  # 0 = fail, 1 = pass

# Sigmoid function (S-shaped curve)
def sigmoid(x):
    return 1 / (1 + math.exp(-x))

# Logistic regression prediction
def predict(x):
    return sigmoid(1.5 * x - 6)

# Predict values for given x_data
predicted_values = [predict(x) for x in x_data]

# Print predictions
print("Predicted values:")
for i in range(len(x_data)):
    print(f"Study Hours: {x_data[i]} --> Pass Chance: {predicted_values[i]:.2f}")

# Plot data points (original)
plt.scatter(x_data, y_data, color='orange', label='Actual Data (Pass/Fail)', s=80, 
edgecolor='black')

# Plot logistic regression curve
x_range = [i/10 for i in range(0, 100)]
y_range = [predict(x) for x in x_range]
plt.plot(x_range, y_range, color='blue', label='Logistic Regression Curve')

# Add background grid and labels
plt.title("Logistic Regression Analysis: Study Hours vs Pass Chance)", color='darkblue', fontsize=12)
plt.xlabel("Study Hours", color='green')
plt.ylabel("Pass Probability", color='brown')
plt.grid(True, linestyle='--', alpha=0.5)
plt.legend()
plt.show()