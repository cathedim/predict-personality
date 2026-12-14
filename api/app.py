from flask_openapi3 import OpenAPI, Info, Tag
from flask import redirect
from urllib.parse import unquote

from model import *
from schemas import *
from flask_cors import CORS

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
    """Redirects to Swagger (Documentation)
    """
    return redirect('/openapi/swagger')

@app.post("/predict_personality", 
         tags=[tag_predict]
         #responses={"200": str, "400": ErroSchema}
 )
def predict_personality(form: PersonSchema):
    """Adiciona novo livro, recebendo nome, autor, ano de publicação e capa
    """    
    
    """if not str(form.ano_publicacao).isnumeric():
        return f"Erro: ano de publicação precisa ser um número!", 400
    
    if (".jpg" not in form.capa) and (".png" not in form.capa) and (".jpeg" not in form.capa):
        return f"Erro: endereço de imagem para capa precisa terminar em '.jpg', '.png' ou '.jpeg'!", 400
    """

    preprocessing = PreProcessing()
    pipeline = Pipeline()

    X_input = preprocessing.prepare_form(form)
    model_path = "./machine-learning/pipelines/rf_personality_pipeline.pkl"
    modelo = pipeline.carrega_pipeline(model_path)
    # Realizando a predição
    personality = modelo.predict(X_input)[0]

    try:

        return return_personality(personality), 200
    except Exception as e:
        return f"Couldn't predict person. {e.message}", 400

if __name__ == "__main__":
    app.run(debug=True)