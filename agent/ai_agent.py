from strands import Agent
from strands.models.ollama import OllamaModel
from tools.docker_monitor import get_docker_report


model = OllamaModel(
    host="http://localhost:11434",
    model_id="llama3.2"
)

agent = Agent(model=model)

docker_report = get_docker_report()

prompt = f"""
You are a Docker monitoring assistant.

Analyze this Docker environment:

{docker_report}

Tell me:
1. Which containers are running?
2. Which containers are stopped?
3. Are there any obvious problems?
4. Give a short overall health assessment.
"""

response = agent(prompt)

print("\n===== AI DOCKER ANALYSIS =====")
print(response)