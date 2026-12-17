import pickle

class Pipeline:
    def __init__(self):
        self.pipeline = None
    
    def loads_pipeline(self, path):
        with open(path, 'rb') as file:
             self.pipeline = pickle.load(file)
        return self.pipeline