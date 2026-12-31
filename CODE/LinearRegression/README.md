# Linear Regression from Scratch

An implementation of Simple Linear Regression using Python and NumPy without relying on built-in machine learning algorithms.

This project is part of my Machine Learning journey, inspired by Andrew Ng's Machine Learning Specialization.

## Overview

Linear Regression is a supervised machine learning algorithm used to predict continuous numerical values by finding the best-fit linear relationship between input features and target values.

The objective is to minimize prediction error by optimizing the model parameters using Gradient Descent.

## Mathematical Foundations

### 1. Model Representation

$$
f_{w,b}(x) = wx + b
$$

Where:

- $x$ — Input feature
- $w$ — Weight (slope)
- $b$ — Bias (intercept)
- $f_{w,b}(x)$ — Predicted output

### 2. Cost Function

The cost function measures the difference between predicted and actual values.

$$
J(w,b) = \frac{1}{2m}\sum_{i=1}^{m}(wx^{(i)}+b-y^{(i)})^2
$$

The objective is to find the values of $w$ and $b$ that minimize this cost.

### 3. Gradient Descent

Gradient Descent iteratively updates the model parameters to minimize the cost function.

**Weight Gradient:**

$$
\frac{\partial J}{\partial w} =
\frac{1}{m}\sum_{i=1}^{m}(wx^{(i)}+b-y^{(i)})x^{(i)}
$$

**Bias Gradient:**

$$
\frac{\partial J}{\partial b} =
\frac{1}{m}\sum_{i=1}^{m}(wx^{(i)}+b-y^{(i)})
$$

**Parameter Updates:**

$$
w = w - \alpha\frac{\partial J}{\partial w}
$$

$$
b = b - \alpha\frac{\partial J}{\partial b}
$$

Here, $\alpha$ represents the learning rate.

## Implementation

The algorithm follows these steps:

1. Initialize weight and bias to zero.
2. Calculate predictions for each training example.
3. Compute prediction errors.
4. Calculate weight and bias gradients.
5. Update both parameters simultaneously.
6. Repeat for a specified number of iterations.
7. Return the optimized parameters.

## Features

- Linear Regression implemented from scratch
- Custom cost function
- Batch Gradient Descent
- Simultaneous parameter updates
- Configurable learning rate
- Configurable training iterations
- Prediction and data visualization using Matplotlib

## Technologies Used

- Python
- NumPy
- Matplotlib

## Installation

Install the required dependencies:

```bash
pip install numpy matplotlib
```

## Concepts Learned

- Supervised Learning
- Simple Linear Regression
- Model Representation
- Squared Error Cost Function
- Gradient Descent
- Partial Derivatives
- Learning Rate
- Training Iterations
- Parameter Optimization
- Data Visualization
- Model Predictions

## Future Improvements

- Multiple Linear Regression
- Vectorized implementation
- Feature scaling and normalization
- Cost convergence visualization
- Model evaluation using MAE, MSE and R²
- Comparison with Scikit-learn

## Learning Resources

- Andrew Ng — Machine Learning Specialization
- NumPy Documentation
- Matplotlib Documentation

## Author

**Mohit Kunwar**

B.Tech CSE (Artificial Intelligence and Machine Learning)

Building a strong foundation in Machine Learning through mathematical understanding and from-scratch implementations.

---

*Understand the mathematics. Implement the algorithm. Build the intuition.*

