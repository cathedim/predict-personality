# Personality prediction

Predicts whether you're an extrovert or an introvert. Trained machine learning model through [this dataset](https://www.kaggle.com/datasets/rakeshkapilavai/extrovert-vs-introvert-behavior-data/data).

## Install dependencies

To install dependencies, run the following commands:

### `cd api`
### `pip install -r requirements.txt`

<sub>_Suggested python version: 3.15.2_</sub>

### Virtual envionment

It's recommended that you have a [virtual environment](https://flask.palletsprojects.com/en/stable/installation/#virtual-environments) for the app.

## Running the app

To run the app, use the following command (from the api folder):

### `flask --app app run`

Open the **/front/index.html** file on your browser.
Alternatively, you may also access the Swagger through [http://localhost:5000](http://localhost:5000).

## Running the tests

To run the tests, use the following command:

### `pytest -v tests.py`