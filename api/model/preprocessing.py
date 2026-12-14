from sklearn.model_selection import train_test_split
import pickle
import numpy as np

class PreProcessing:

    def __init__(self):
        """Inicializa o preprocessador"""
        pass

    def split_train_test(self, dataset, percentual_test, seed=7):
        """ Cuida de todo o pré-processamento. """
        # limpeza dos dados e eliminação de outliers

        # feature selection

        # divisão em treino e teste
        X_train, X_test, Y_train, Y_test = self.__preparar_holdout(dataset,
                                                                  percentual_test,
                                                                  seed)
        # normalização/padronização
        
        return (X_train, X_test, Y_train, Y_test)
    
    def __prepare_holdout(self, dataset, percentual_test, seed):
        """ Divide os dados em treino e teste usando o método holdout.
        Assume que a variável target está na última coluna.
        O parâmetro test_size é o percentual de dados de teste.
        """
        data = dataset.values
        X = data[:, 0:-1]
        Y = data[:, -1]
        return train_test_split(X, Y, test_size=percentual_test, random_state=seed)

    def prepare_form(self, form):
        """ Prepara os dados recebidos do front para serem usados no modelo. """
        X_input = np.array([form.time_spent_alone,
                            form.stage_fear,
                            form.social_event_attendance,
                            form.going_outside,
                            form.drained_after_socializing,
                            form.friends_circle_size,
                            form.post_frequency
                        ])
        # Faremos o reshape para que o modelo entenda que estamos passando
        X_input = X_input.reshape(1, -1)
        return X_input
    
    def scaler(self, X_train):
        """ Normaliza os dados. """
        # normalização/padronização
        scaler = pickle.load(open('./MachineLearning/scalers/minmax_scaler_diabetes.pkl', 'rb'))
        reescaled_X_train = scaler.transform(X_train)
        return reescaled_X_train