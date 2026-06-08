from agents.trend_agent import TrendAgent

agent = TrendAgent()

topics = agent.get_topics()

for topic in topics:
    print(topic)
