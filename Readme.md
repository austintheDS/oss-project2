# OSS Project 2 Report

* Name: 최우석
* Student ID: 12223613

***

## Project #2-1

### Objective

Analyze KBO player statistics using the pandas library.

### Tasks

#### 1\. Top 10 Players by Year \(2015\~2018\)

For each season from 2015 to 2018, the top 10 players were extracted based on the following statistics:

* Hits (H)
* Batting Average (avg)
* Home Runs (HR)
* On-Base Percentage (OBP)

The data was filtered by year and sorted in descending order for each category.

#### 2\. Highest WAR by Position in 2018

For the 2018 season, the player with the highest WAR was selected for each position:

* Catcher
* First Baseman
* Second Baseman
* Third Baseman
* Shortstop
* Left Fielder
* Center Fielder
* Right Fielder

#### 3\. Correlation Analysis

The correlation between salary and the following statistics was calculated:

* R
* H
* HR
* RBI
* SB
* war
* avg
* OBP
* SLG

Among these variables, RBI showed the highest correlation with salary.

***

## Project #2-2

### Objective

Predict player salary using machine learning models provided by scikit-learn.

### Data Preprocessing

1. Sorted the dataset by year in ascending order.
2. Split the dataset into training and test sets.
3. Used salary as the target value and multiplied it by 0.001.
4. Extracted only numerical features:

age, G, PA, AB, R, H, 2B, 3B, HR, RBI, SB, CS, BB, HBP, SO, GDP, fly, war

### Models

#### Decision Tree Regressor

Used DecisionTreeRegressor to train and predict salaries.

#### Random Forest Regressor

Used RandomForestRegressor to train and predict salaries.

#### Support Vector Machine

Used StandardScaler and SVR through a pipeline for salary prediction.

### Evaluation

Root Mean Squared Error (RMSE) was used to evaluate model performance.

### Result

Decision Tree Test RMSE: 27.848

Random Forest Test RMSE: 22.586

SVM Test RMSE: 32.380

Among the tested models, Random Forest achieved the lowest RMSE and showed the best prediction performance.