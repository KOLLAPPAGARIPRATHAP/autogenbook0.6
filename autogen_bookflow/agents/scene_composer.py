from autogen_agentchat.agents import AssistantAgent

def create_scene_composer(genre: str, model_client):
    backstory = (
        f"You are a skilled storyteller specializing in vivid, immersive {genre} scenes. "
        "You take a single plot point and expand it into a 200–300 word scene "
        "with strong imagery, emotional engagement, and genre-consistent style."
    )
    return AssistantAgent(
        name="SceneComposer",
        model_client=model_client,
        system_message=backstory
    )
