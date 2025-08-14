import asyncio
from agents.plot_architect import create_plot_architect
from agents.scene_composer import create_scene_composer
from config import create_model_client


async def run_story_generation(user_prompt: str, genre: str):
    model_client = create_model_client() 
    
    plot_architect = create_plot_architect(genre, model_client)
    scene_composer = create_scene_composer(genre, model_client)

    plot_prompt = (
        f"Create a 3–5 point plot outline for a {genre} story based on this idea: '{user_prompt}'."
    )
    plot_response = await plot_architect.run(task=plot_prompt)
    plot_outline = plot_response.text.strip()

    first_plot_point = ""
    for line in plot_outline.splitlines():
        if line.strip():
            first_plot_point = line.strip()
            break

    scene_prompt = (
        f"Take this plot point: '{first_plot_point}' and write a 200–300 word scene "
        "with strong imagery, emotional engagement, and genre-consistent style. End with 'TERMINATE'."
    )
    scene_response = await scene_composer.run(task=scene_prompt)
    scene_text = scene_response.text.replace("TERMINATE", "").strip()

    return plot_outline, scene_text
