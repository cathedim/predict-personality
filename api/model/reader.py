import pandas as pd

class Reader:
    def __init__(self):
        pass

    def read_csv(self, url: str, atributos: list):
        return pd.read_csv(url, names=atributos, header=0, skiprows=0, delimiter=',')