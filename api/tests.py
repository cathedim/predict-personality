from model import *

# pytest -v tests.py

reader = Reader()
model = Model()
accuracy = Accuracy()
pipeline = Pipeline()

csv = "./machine-learning/data/test_dataset_personality.csv"
columns = ['Time_spent_Alone','Stage_fear','Social_event_attendance','Going_outside','Drained_after_socializing','Friends_circle_size','Post_frequency']

dataset = reader.read_csv(csv, columns)
array = dataset.values
X = array[:,0:-1]
y = array[:,-1]

def test_lr():
    model_lr = model.uploads_model('./machine-learning/models/rf_personality_classifier.pkl')
    acuraccy_lr = accuracy.validate(model_lr, X, y)

    assert acuraccy_lr >= 0.78


def test_knn():
    model_knn = model.uploads_model('./machine-learning/models/rf_personality_classifier.pkl')
    accuracy_knn = accuracy.validate(model_knn, X, y)

    assert accuracy_knn >= 0.78


def test_rf():
    model_rf = pipeline.loads_pipeline('./machine-learning/pipelines/rf_personality_pipeline.pkl')
    accuracy_rf = accuracy.validate(model_rf, X, y)

    assert accuracy_rf >= 0.78
