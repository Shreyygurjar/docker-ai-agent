
from strands import Agent, tool
from strands.models.ollama import OllamaModel
from tools.docker_monitor import get_docker_report
from tools.docker_service import DockerService


@tool
def inspect_docker():
    """Get current Docker container status, health, CPU and memory."""
    return get_docker_report()


@tool
def inspect_container_logs(container_name: str):
    """Get the latest 20 log lines from a Docker container."""
    try:
        docker = DockerService()
        container = docker.client.containers.get(container_name)
        return docker.get_container_logs(container, lines=20)
    except Exception as error:
        return f"Unable to retrieve logs: {error}"


model = OllamaModel(
    host="http://localhost:11434",
    model_id="llama3.2",
)

agent = Agent(
    model=model,
    tools=[inspect_docker, inspect_container_logs],
    callback_handler=None,
)


def main():
    print("\n🐳 AI Docker Assistant")
    print("Ask about your Docker containers.")
    print("Type 'exit' to quit.\n")

    while True:
        try:
            question = input("You: ").strip()

            if question.lower() in {"exit", "quit"}:
                print("Assistant: Goodbye!")
                break

            if not question:
                continue

            if question.lower() in {"hello", "hi", "hey", "hello!", "hi!"}:
                print("Assistant: Hello! Ask me about your Docker containers.\n")
                continue

            response = agent(
                f"""You are a concise Docker monitoring assistant.

User question: {question}

Instructions:
- Use inspect_docker for container status, health, CPU, or memory questions.
- Use inspect_container_logs when the user asks about logs.
- Show only matching containers when asked for running, stopped, or healthy containers.
- Use actual Docker data; never invent results.
- Show each docker data in clean and easily understandable fomat
- Do not repeat the question.
- Return one concise final answer.
"""
            )

            print(f"\nAssistant: {response}\n")

        except KeyboardInterrupt:
            print("\nAssistant: Goodbye!")
            break
        except Exception as error:
            print(f"\nError: {error}\n")


if __name__ == "__main__":
    main()
