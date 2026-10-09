import docker


class DockerService:

    def __init__(self):
        self.client = docker.from_env()

    def get_containers(self):
        return self.client.containers.list(all=True)

    def get_container_logs(self, container, lines=10):
        logs = container.logs(tail=lines)
        return logs.decode("utf-8", errors="replace")

    def get_container_stats(self, container):
        return container.stats(stream=False)

    def get_cpu_percent(self, stats):
        cpu_delta = (
            stats["cpu_stats"]["cpu_usage"]["total_usage"]
            - stats["precpu_stats"]["cpu_usage"]["total_usage"]
        )

        system_delta = (
            stats["cpu_stats"]["system_cpu_usage"]
            - stats["precpu_stats"]["system_cpu_usage"]
        )

        if system_delta > 0 and cpu_delta > 0:
            cpu_count = stats["cpu_stats"].get("online_cpus", 1)
            return (cpu_delta / system_delta) * cpu_count * 100

        return 0.0

    def get_memory_percent(self, stats):
        memory_usage = stats["memory_stats"].get("usage", 0)
        memory_limit = stats["memory_stats"].get("limit", 0)

        if memory_limit:
            return (memory_usage / memory_limit) * 100

        return 0.0