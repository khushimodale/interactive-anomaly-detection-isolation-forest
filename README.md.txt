# Interactive Anomaly Detection System

## Overview
An interactive web-based anomaly detection system built using the Isolation Forest algorithm.

## Features
- Upload CSV datasets.
- Detect anomalies using Isolation Forest.
- Adjust contamination and number of estimators.
- Visualize normal and anomalous points using Plotly.js.
- View anomaly scores and results in a table.
- Load an example dataset.

## Technologies Used
- Python
- Flask
- Pandas
- NumPy
- Scikit-learn
- Plotly.js
- HTML and CSS

## Installation

Install the required packages:

pip install -r requirements.txt

## Run the Application

Run the following command:

python app.py

Open this URL in your browser:

http://127.0.0.1:5000

## Dataset Requirements
- Upload a CSV file.
- At least two numeric columns are required.
- At least five valid numeric rows are required.

## Algorithm
Isolation Forest is an unsupervised machine learning algorithm that identifies unusual data points by isolating observations.

## Cloud Deployment
The application can be deployed on Render using Gunicorn.

Start command:

gunicorn app:app