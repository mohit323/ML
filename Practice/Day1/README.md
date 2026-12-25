# Day 01 - Machine Learning Fundamentals

## Overview

Day 1 of my Machine Learning journey focuses on understanding the fundamental concepts of AI and ML, the mathematics behind model training, and implementing Linear Regression and Gradient Descent from scratch using Python.

## Topics Covered

### 1. Introduction to Artificial Intelligence
- Artificial Intelligence (AI)
- Machine Learning (ML)
- Deep Learning (DL)
- Traditional Programming vs Machine Learning

### 2. Types of Machine Learning
- Supervised Learning
- Unsupervised Learning
- Semi-Supervised Learning
- Reinforcement Learning

### 3. Supervised Learning
- Features and Labels
- Hypothesis Function
- Regression
- Classification
- Generalization

### 4. Simple Linear Regression

The objective of Linear Regression is to find the best-fitting relationship between input features and target values.

Hypothesis function:

$$
\hat{y} = wx + b
$$

Where:

- `x` = Input feature
- `w` = Weight or slope
- `b` = Bias or intercept
- `ŷ` = Predicted output

### 5. Loss Functions

- Mean Absolute Error (MAE)
- Mean Squared Error (MSE)
- Residual Sum of Squares (RSS)

Mean Squared Error:

$$
MSE = \frac{1}{n}\sum_{i=1}^{n}(y_i-\hat{y}_i)^2
$$

### 6. Gradient Descent

Gradient Descent is an optimization algorithm used to minimize the cost function by iteratively updating model parameters.

$$
w = w-\alpha\frac{\partial J}{\partial w}
$$

Concepts explored:

- Gradient and partial derivatives
- Learning rate
- Parameter optimization
- Convergence
- Oscillation
- Divergence
- Hyperparameters

### 7. Linear Regression from Scratch

Implemented Simple Linear Regression using Batch Gradient Descent without relying on external machine learning libraries.

Partial derivatives:

$$
\frac{\partial J}{\partial w}
=\frac{2}{n}\sum_{i=1}^{n}(\hat{y}_i-y_i)x_i
$$

$$
\frac{\partial J}{\partial b}
=\frac{2}{n}\sum_{i=1}^{n}(\hat{y}_i-y_i)
$$

### Training Dataset

| Input (x) | Target (y) |
|-----------|------------|
| 1 | 3 |
| 2 | 5 |
| 3 | 7 |
| 4 | 9 |
| 5 | 11 |

### Training Configuration

| Parameter | Value |
|-----------|-------|
| Initial Weight | 0 |
| Initial Bias | 0 |
| Learning Rate | 0.01 |
| Epochs | 2000 |
| Cost Function | MSE |
| Optimizer | Batch Gradient Descent |

### Expected Results

| Parameter | Approximate Value |
|-----------|-------------------|
| Weight | 2.0 |
| Bias | 1.0 |
| Prediction for x = 8 | 17.0 |

Learned hypothesis:

$$
\hat{y}\approx 2x+1
$$

### 8. Polynomial Regression
- Higher-degree polynomial functions
- Mathematical formulation
- Partial derivatives
- Model complexity

### 9. Bias-Variance Trade-off
- Underfitting
- Overfitting
- High Bias
- High Variance
- Generalization

### 10. Classification Evaluation Metrics
- Confusion Matrix
- True Positive and True Negative
- False Positive and False Negative
- Accuracy
- Precision
- Recall
- F1 Score

## Practical Implementations

- Gradient Descent from Scratch
- Learning Rate Experimentation
- Simple Linear Regression from Scratch

## Technologies Used

- Python
- Jupyter Notebook
- Mathematics
- Calculus
- Statistics

## Key Learning Outcomes

- Understanding the mathematical foundations of Machine Learning.
- Deriving gradients using partial differentiation.
- Understanding how models learn and update their parameters.
- Implementing optimization algorithms without external libraries.
- Understanding model evaluation and generalization.
- Analyzing the effects of different learning rates.

## Next Milestone

Day 02 - Data Preprocessing

## Author

**Mohit Kunwar**

B.Tech Computer Science and Engineering (AI & ML)  
SRM Institute of Science and Technology

---

Part of my ongoing journey to understand Machine Learning
from mathematical foundations to practical implementations.
