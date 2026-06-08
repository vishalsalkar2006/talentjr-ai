from agents.factcheck_agent import FactCheckAgent

agent = FactCheckAgent()

result = agent.check(
    "CBSE Class 10 Science",
    "Water boils at 100°C at standard atmospheric pressure."
)

print(result)
