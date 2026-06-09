from agents.scene_agent import SceneAgent

agent = SceneAgent()

result = agent.generate(
    "CBSE Class 10 Science",
    """
    Science helps us understand the natural world.
    It includes Physics, Chemistry and Biology.
    """
)

print(result)
