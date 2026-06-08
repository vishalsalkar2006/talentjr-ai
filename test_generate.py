from agents.content_agent import ContentAgent

agent = ContentAgent()

topic = "NCERT Solutions Class 10 Science"

article = agent.generate(topic)

print(article)
