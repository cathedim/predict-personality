from flask_openapi3 import OpenAPI, Info, Tag
from flask import redirect

from model import *
from flask_cors import CORS

from schemas import ErrorSchema
from schemas.person_schema import PersonSchema, return_personality

info = Info(title="Predict Personality API", version="1.0.0")
app = OpenAPI(
    __name__, info=info, static_folder="../front", static_url_path="/front"
)
CORS(app)

tag_doc = Tag(name="Documentation")
tag_predict = Tag(name="Predict")

@app.get('/', tags=[tag_doc])
def home():
    return redirect('/openapi/swagger')

@app.post("/predict_personality", 
         tags=[tag_predict])
def predict_personality(form: PersonSchema):
    preprocessing = PreProcessing()
    pipeline = Pipeline()

    X_input = preprocessing.prepare_form(form)
    model_path = "./machine-learning/pipelines/rf_personality_pipeline.pkl"
    modelo = pipeline.loads_pipeline(model_path)
    personality = modelo.predict(X_input)[0]

    try:
        return return_personality(personality), 200
    except Exception as e:
        return f"Couldn't predict personality. {e.message}", 400