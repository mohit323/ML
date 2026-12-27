import numpy as np
import matplotlib.pyplot as plt


def calculate_output(x,w,b):
    m = x.shape[0]
    f_wb = np.zeros(m)
    for i in range(m):
        f_wb[i] = w*x[i]+b

    return f_wb

def calculate_cost(temp_fwb,y):
    m = temp_fwb.shape[0]
    cost_sum = 0
    for i in range(m):
        cost = (temp_fwb[i] - y[i])**2
        cost_sum += cost
    total_cost = (1/(2*m))*(cost_sum)
    return total_cost

x_train = np.array([1.0,2.0])
y_train = np.array([300.0,500.0])

w = 200
b = 100

temp_fwb = calculate_output(x_train, w , b)
print(temp_fwb)

total_cost = calculate_cost(temp_fwb,y_train)
print(total_cost)
plt.plot(x_train,temp_fwb,label='Predicted data',c='b')
plt.scatter(x_train,y_train,label='Actual data',c='r')
plt.title("House price")
plt.xlabel("SIZE OF HOUSE IN 1000s OF SQFT")
plt.ylabel("PRICE OF HOUSE IN 1000s OF DOLLARS")
plt.legend()
plt.show()