import time
from tools.docker_monitor import get_docker_report


def monitor_docker(interval=30):
    print("Starting continuous Docker monitoring...")
    print("Press Ctrl+C to stop.\n")

    try:
        while True:
            print("\n===== DOCKER STATUS =====")

            report = get_docker_report()

            for container in report:
                print(
                    f"Container: {container['name']} | "
                    f"Status: {container['status']} | "
                    f"Health: {container.get('health', 'UNKNOWN')}"
                )

            time.sleep(interval)

    except KeyboardInterrupt:
        print("\nMonitoring stopped.")


if __name__ == "__main__":
    monitor_docker()