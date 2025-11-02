import subprocess
import os

docker_containers = []
docker_compose_containers = []

username = os.getlogin()

home_path = f"/home/{username}"

def get_status(container: str) -> str:
    result = subprocess.run(
        ["docker", "inspect", "-f", "{{.State.Status}}", container],
        capture_output=True, text=True
    )
    return result.stdout.strip() if result.returncode == 0 else "not_found"


for container in docker_containers:
    status = get_status(container)
    print(f"[{container}] status = {status}")

    if status != "running":
        subprocess.run(["docker", "start", container], check=True)
    else:
        subprocess.run(["docker", "restart", container], check=True)


for container in docker_compose_containers:
    status = get_status(container)
    print(f"[{container}] status = {status}")

    path = f"{home_path}/{container}"

    if status != "running":
        subprocess.run(["docker", "compose", "up", "-d"], cwd=path, check=True)
    else:
        subprocess.run(["docker", "compose", "restart"], cwd=path, check=True)