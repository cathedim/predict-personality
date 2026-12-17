from sklearn.model_selection import train_test_split
import pickle
import numpy as np

class PreProcessing:
    def __init__(self):
        pass

    def split_train_test(self, dataset, percentual_test, seed=7):
        X_train, X_test, Y_train, Y_test = self.__preparar_holdout(dataset,
                                                                  percentual_test,
                                                                  seed)
        
        return (X_train, X_test, Y_train, Y_test)
    
    def __prepare_holdout(self, dataset, percentual_test, seed):
        data = dataset.values
        X = data[:, 0:-1]
        Y = data[:, -1]

        return train_test_split(X, Y, test_size=percentual_test, random_state=seed)

    def prepare_form(self, form):
        X_input = np.array([form.time_spent_alone,
                            form.stage_fear,
                            form.social_event_attendance,
                            form.going_outside,
                            form.drained_after_socializing,
                            form.friends_circle_size,
                            form.post_frequency
                        ])
        X_input = X_input.reshape(1, -1)

        return X_input
    
    def scaler(self, X_train):
        scaler = pickle.load(open('./machine-learning/scalers/minmax_scaler_personality.pkl', 'rb'))

        return scaler.transform(X_train)