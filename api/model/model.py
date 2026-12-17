import pickle

class Model:
    def __init__(self):
        self.model = None
    
    def uploads_model(self, path):
        if path.endswith('.pkl'):
            with open(path, 'rb') as file:
                self.model = pickle.load(file)
        else:
            raise Exception('Error on file')
        return self.model
    
    def preditor(self, X_input):
        if self.model is None:
            raise Exception('Must use uploads_model() first.')
        return self.model.predict(X_input)