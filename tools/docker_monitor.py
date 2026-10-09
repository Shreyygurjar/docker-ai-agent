from tools.docker_service import DockerService


def get_docker_report():
    docker = DockerService()
    containers = docker.get_containers()

    report = []

    for container in containers:
        data = {
            "name": container.name,
            "status": container.status,
            "image": container.image.tags,
        }

        if container.status == "running":
            stats = docker.get_container_stats(container)

            cpu = round(docker.get_cpu_percent(stats), 2)
            memory = round(docker.get_memory_percent(stats), 2)

            data["cpu_percent"] = cpu
            data["memory_percent"] = memory

            # Basic health assessment
            if cpu > 80 or memory > 80:
                data["health"] = "WARNING"
            else:
                data["health"] = "HEALTHY"

        else:
            data["health"] = "STOPPED"
            data["logs"] = docker.get_container_logs(container, lines=5)

        report.append(data)

    return report


if __name__ == "__main__":
    report = get_docker_report()

    for container in report:
        print(container)