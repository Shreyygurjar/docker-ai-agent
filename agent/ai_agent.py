
from strands import Agent, tool
from strands.models.ollama import OllamaModel

from tools.docker_monitor import (
    get_docker_report,
    get_running_containers,
    get_stopped_containers,
)
from tools.docker_service import DockerService


# Tool 1: Inspect all Docker containers
@tool
def inspect_docker():
    """Get all Docker containers with their status, health, CPU, and memory."""
    return get_docker_report()


# Tool 2: Show only running containers
@tool
def show_running_containers():
    """Show only containers currently running in Docker."""
    return get_running_containers()


# Tool 3: Show only stopped containers
@tool
def show_stopped_containers():
    """Show only stopped, exited, created, or dead containers."""
    return get_stopped_containers()


# Tool 4: Get logs for a specific container
@tool
def inspect_container_logs(container_name: str):
    """Get the latest 20 log lines from a Docker container."""
    try:
        docker_service = DockerService()
        container = docker_service.client.containers.get(container_name)
        return docker_service.get_container_logs(container, lines=20)
    except Exception as error:
        return f"Unable to retrieve logs: {error}"


# Local Ollama model
model = OllamaModel(
    host="http://localhost:11434",
    model_id="llama3.2",
)


# Create the AI agent
agent = Agent(
    model=model,
    tools=[
        inspect_docker,
        show_running_containers,
        show_stopped_containers,
        inspect_container_logs,
    ],
    callback_handler=None,
)


def main():
    print("\n🐳 AI Docker Assistant")
    print("Ask questions about your Docker containers.")
    print("Examples:")
    print("- Show me running containers")
    print("- Show me stopped containers")
    print("- Which container uses the most memory?")
    print("- Show logs for devops-ecommerce-project-backend-1")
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
                f"""
You are a concise AI Docker monitoring assistant.

User question: {question}

Rules:
1. Use actual results returned by Docker tools. Never invent container names,
   statuses, CPU usage, memory usage, or logs.
2. For questions about running containers, call show_running_containers.
3. For questions about stopped, exited, created, or dead containers,
   call show_stopped_containers.
4. For general container status, CPU, memory, or health questions,
   call inspect_docker.
5. For log requests, call inspect_container_logs with the exact container name.
6. Answer only what the user asked.
7. Keep the final answer concise and easy to understand.
8. Do not repeat the user's question.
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
