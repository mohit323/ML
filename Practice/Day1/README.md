Day 01 — Machine Learning Fundamentals
Part of my AI/ML learning journey during the C-DAC AI & ML certification programme.
Overview
Day 1 focused on the foundations of machine learning, the mathematics behind model training, and implementing simple linear regression from scratch in Python. The goal was to understand how a model learns its parameters rather than simply relying on a machine learning library.
Topics Covered
Topic	Concepts
AI, ML and Deep Learning	Definitions, relationships and applications
Types of Machine Learning	Supervised, unsupervised, semi-supervised and reinforcement learning
Supervised Learning	Features, targets, regression, classification and generalization
Linear Regression	Hypothesis function, slope, intercept and ordinary least squares
Loss Functions	Residuals, RSS, MAE and MSE
Gradient Descent	Derivatives, partial derivatives, learning rate and convergence
Polynomial Regression	Higher-order features and model flexibility
Bias–Variance Trade-off	Underfitting, overfitting and performance on unseen data
Classification Metrics	Confusion matrix, accuracy, precision, recall and F1 score
Mathematics Behind Model Training
Simple Linear Regression
The hypothesis function predicts a numerical target using a single input feature:
\[
\hat{y} = wx+b
\]
Here, $w$ is the slope, $b$ is the intercept, and $x$ is the input feature.
Mean Squared Error
\[
J(w,b)=\frac{1}{n}\sum_{i=1}^{n}(wx_i+b-y_i)^2
\]
The objective is to minimize the cost by adjusting the model parameters.
Gradient Descent
For the prediction error $e_i=wx_i+b-y_i$, the partial derivatives are:
\[
\frac{\partial J}{\partial w}=\frac{2}{n}\sum_{i=1}^{n}e_ix_i
\]
\[
\frac{\partial J}{\partial b}=\frac{2}{n}\sum_{i=1}^{n}e_i
\]
The parameters are updated simultaneously:
\[
w \leftarrow w-\alpha\frac{\partial J}{\partial w}
\]
\[
b \leftarrow b-\alpha\frac{\partial J}{\partial b}
\]
The learning rate $\alpha$ controls the size of each update.
Implementations
1. Gradient Descent from Scratch
Implemented gradient descent for the quadratic cost function:
\[
J(w)=w^2-6w+10
\]
The gradient is $2w-6$. Starting from zero, a suitable learning rate allows the parameter to approach the minimum at $w=3$.

Learning rate experiments demonstrated slow convergence, stable convergence, oscillation and divergence.
2. Simple Linear Regression from Scratch
Trained a linear regression model using pure Python and batch gradient descent.

Training data:
Input (x)	Target (y)
1	3
2	5
3	7
4	9
5	11
Training configuration:
- Initial slope: 0
- Initial intercept: 0
- Learning rate: 0.01
- Training iterations: 2,000
- Optimization: Batch gradient descent
- Loss: Mean squared error
Expected results:
Parameter	Value (approx.)
Learned slope	2
Learned intercept	1
Prediction for x = 8	17
The learned relationship is approximately $\hat{y}=2x+1$.
Key Takeaways
- Machine learning is a subset of AI; not every AI system learns from data.
- Low training error alone does not guarantee good generalization.
- MSE penalizes large errors more heavily than MAE.
- The gradient determines the local direction and rate of change of the cost function.
- A learning rate that is too large can cause gradient descent to diverge.
- Polynomial regression remains linear in its trainable coefficients.
- Accuracy can be misleading on imbalanced datasets; precision, recall and F1 provide additional insight.
Technologies Used
- Python
- Core Python loops and arithmetic
- Mathematics: calculus, statistics and optimization
The from-scratch implementations do not require external libraries.
What's Next?
Day 02: Data Preprocessing — handling missing values, encoding categorical features, scaling numerical features and preparing datasets for machine learning.
Author
Mohit Kunwar
B.Tech CSE (AI & ML) — SRM Institute of Science and Technology

This repository documents my progress in learning machine learning through mathematical intuition, practical implementation and experimentation.
