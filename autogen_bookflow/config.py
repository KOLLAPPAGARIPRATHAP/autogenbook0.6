from autogen_ext.models.openai import OpenAIChatCompletionClient
import os 
def create_model_client():
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise ValueError("OPENAI_API_KEY not found.")
    
    return OpenAIChatCompletionClient(
        model="gpt-4o-mini",
        api_key=api_key
    )
