import numpy as np
import matplotlib.pyplot as plt

# Data
x = np.array([1, 2, 3, 4])
y = np.array([2, 4, 6, 8])

# Parameters
w = 0.0
b = 0.0
lr = 0.01
epochs = 100

# Track loss
losses = []

# Gradient Descent Loop
for epoch in range(epochs):
    y_pred = w * x + b
    error = y_pred - y
    loss = np.mean(error ** 2)
    losses.append(loss)

    # Gradients
    dw = np.mean(2 * error * x)
    db = np.mean(2 * error)

    # Update
    w -= lr * dw
    b -= lr * db

# Final model
print(f"Learned weight: {w:.4f}, bias: {b:.4f}, final loss: {losses[-1]:.4f}")

# Plot data and learned line
plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
plt.scatter(x, y, color='blue', label='Data')
plt.plot(x, w * x + b, color='red', label='Learned Line')
plt.title('Single Neuron Prediction')
plt.xlabel('x')
plt.ylabel('y')
plt.legend()

# Plot loss curve
plt.subplot(1, 2, 2)
plt.plot(range(epochs), losses, color='green')
plt.title('Loss Over Time')
plt.xlabel('Epoch')
plt.ylabel('MSE Loss')

plt.tight_layout()
plt.show()
