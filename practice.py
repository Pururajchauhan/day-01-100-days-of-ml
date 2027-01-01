"""
Day 1 - Introduction to Machine Learning
Author: Pururaj Chauhan

This program trains a simple linear regression model that learns
how house price depends on house size, then predicts a new price.
"""

import numpy as np
from sklearn.linear_model import LinearRegression


def main():
    # Training data: house size (square feet) and price (thousand rupees)
    sizes = np.array([[500], [700], [900], [1100], [1300], [1500]])
    prices = np.array([2500, 3400, 4300, 5200, 6100, 7000])

    # Create and train the model
    model = LinearRegression()
    model.fit(sizes, prices)

    print("Day 1 - Introduction to Machine Learning")
    print("Learned slope:", round(model.coef_[0], 4))
    print("Learned intercept:", round(model.intercept_, 4))

    # Predict the price of a new house of 1000 square feet
    new_size = np.array([[1000]])
    predicted_price = model.predict(new_size)[0]
    print("Predicted price for 1000 sq ft house:", round(predicted_price, 2), "thousand rupees")


if __name__ == "__main__":
    main()
