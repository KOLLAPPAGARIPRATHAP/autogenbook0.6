from autogen_agentchat.agents import AssistantAgent

def create_plot_architect(genre: str, model_client):
    backstory = (
        f"You are a master story planner specializing in the {genre} genre. "
        "Given a user prompt, you create a concise 3–5 point plot outline "
        "that is engaging, coherent, and genre-appropriate."
    )
    return AssistantAgent(
        name="SceneComposer",
        model_client=model_client,
        system_message=backstory
    )

    
