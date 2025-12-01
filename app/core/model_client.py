from google.genai import Client
from app.config.settings import Settings

def get_genai_client():
    client = Client(
        vertexai=True,
        project=Settings.PROJECT_ID,
        location=Settings.LOCATION,
    )
    return client
