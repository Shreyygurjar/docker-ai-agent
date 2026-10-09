
from tools.docker_service import DockerService


def get_docker_report():
    docker = DockerService()
    containers = docker.get_containers()

    report = []

    for container in containers:
        # Refresh status directly from Docker Engine.
        container.reload()

        data = {
            "name": container.name,
            "status": container.status,
            "image": container.image.tags,
            "id": container.short_id,
        }

        if container.status == "running":
            stats = docker.get_container_stats(container)

            data["cpu_percent"] = round(
                docker.get_cpu_percent(stats), 2
            )
            data["memory_percent"] = round(
                docker.get_memory_percent(stats), 2
            )

            if (
                data["cpu_percent"] > 80
                or data["memory_percent"] > 80
            ):
                data["health"] = "WARNING"
            else:
                data["health"] = "HEALTHY"

        else:
            data["health"] = "STOPPED"

        report.append(data)

    return report


def get_running_containers():
    return [
        container
        for container in get_docker_report()
        if container["status"] == "running"
    ]


def get_stopped_containers():
    return [
        container
        for container in get_docker_report()
        if container["status"] in ("exited", "stopped", "created", "dead")
    ]


if __name__ == "__main__":
    for container in get_docker_report():
        print(container)
