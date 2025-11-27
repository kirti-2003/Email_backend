from google.cloud import aiplatform
from config import settings

def init_vertex():
    aiplatform.init(
        project=settings.PROJECT_ID,
        location=settings.LOCATION,
        credentials=None  # auto-load service account from env
    )


def get_gemma_model():
    init_vertex()

    model = aiplatform.GenerativeModel(
        model_name="google/gemma-2-2b-it",  # you can change this to 7b or 9b
    )
    return model
