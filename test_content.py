from agents.content_agent import ContentAgent

agent = ContentAgent()

article = agent.generate(
    "CBSE Class 6 Science"
)

print(article)
