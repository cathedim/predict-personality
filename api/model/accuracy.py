from sklearn.metrics import accuracy_score

class Accuracy:
    def __init__(self):
        pass

    def validate(self, model, X_test, Y_test):
        predict = model.predict(X_test)
        return accuracy_score(Y_test, predict)