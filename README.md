# Day 1 - Introduction to Machine Learning

## What is Machine Learning?
Machine Learning is a way for computers to learn patterns from data instead of following only fixed rules written by a programmer. We give the model examples, it finds a pattern, and then it uses that pattern to make predictions on new data.

For example, if we show a model many houses with their size and price, it can learn how price changes with size and predict the price of a new house.

## Key Concepts
- **Data**: The examples we learn from, such as rows in a table.
- **Features (X)**: The input columns, such as house size and number of rooms.
- **Target (y)**: The output we want to predict, such as house price.
- **Model**: The pattern learned from the data.
- **Training**: The process of learning the pattern from examples.
- **Prediction**: Using the trained model on new, unseen data.
- **Supervised learning**: Learning from labelled data, where the correct answer is known.
- **Unsupervised learning**: Finding hidden groups or patterns in unlabelled data.

## Small Example
Suppose house prices follow this simple pattern:

`price = 50 + 2 x size`

For a house of size 100, the predicted price is `50 + 2 x 100 = 250`.
A machine learning model learns numbers like 50 and 2 from data by itself.

## Practice File
The `practice.py` file in this repository trains a simple linear regression model on house-size data and predicts the price of a new house. Run it with:

```bash
python practice.py
```

## Source Credit
I am learning with the help of the material in my fork:
https://github.com/Pururajchauhan/100-days-of-machine-learning

The original course material belongs to its original author. The notes and code in this repository are written for my own learning practice.
