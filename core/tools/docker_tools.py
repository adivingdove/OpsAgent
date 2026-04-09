import os
import subprocess
import time

from docker.errors import APIError, NotFound
from langchain_core.tools import tool
import docker
from core.helper.llm_util import init_llm
from core.helper.io_util import write_file, read_file
from core.prompts.dockerfile_gen_prompt import prompt_template
# from proxy_setting import setup_proxy

llm = init_llm()

diagnosis_sentence = "\nif a failure occurred, your first action is to use the failure_diagnosis_tool"

@tool("dockerfile_generate_tool")
def dockerfile_generate_tool(readme_path: str, project_path, save_path: str):
    """
    Generate contents of a DockerFile based on README.md, and save the DockerFile in a specific path

    Args:
        - readme_path: path of README.md
        - project_path: path of the project where the Dockerfile works
        - save_path: path of the saved Dockerfile
    """
    requirement = read_file(readme_path)
    prompt = prompt_template.format(requirement=requirement, project_path=project_path)
    # setup_proxy("http://127.0.0.1:7890")
    response = llm.invoke(
        prompt
    )
    dockerfile_text = response.content.strip().replace("```dockerfile", "").replace("```","")

    # write content
    # return dockerfile_text
    return write_file(dockerfile_text, save_path) + diagnosis_sentence


@tool("image_build_tool")
def image_build_tool(docker_file_path: str, image_tag: str):
    """
    Build a Docker image from a specific Dockerfile.

    Args:
        docker_file_path (str): Path to the Dockerfile (relative to build context)
        image_tag (str): Tag name for the resulting image
    """
    original_dir = os.getcwd()
    docker_dir = os.path.dirname(docker_file_path)
    dockerfile_name = os.path.basename(docker_file_path)
    os.chdir(docker_dir)
    cmd = [
        "docker", "build",
        "-t", image_tag,
        "-f", dockerfile_name,
        '.'
    ]

    full_log = []
    try:
        remove_image(image_tag)
        proc = subprocess.Popen(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            bufsize=1,
            universal_newlines=True
        )

        for line in proc.stdout:
            full_log.append(line)

        proc.stdout.close()

    except Exception as e:
        full_log = [f"Exception occurred: {str(e)}"]
        pass
    finally:
        os.chdir(original_dir)

    return ''.join(full_log) + diagnosis_sentence


def remove_image(image_tag: str):
    try:
        client = docker.from_env()
        image = client.images.get(image_tag)
        client.images.remove(image=image.id, force=True)
    except Exception as e:
        pass


@tool("container_run_tool")
def container_run_tool(
        image_tag: str,
        container_name: str,
        internal_port: int,
        expose_port: int
):
    """
        start and run a Docker container from a specified image.

        Args:
            image_tag: The tag of the image to run the container from.
            container_name: The name to assign to the new container.
            internal_port: Port used inside the container.
            expose_port: The host port to map to the container's internal port 9528.
    """
    cmd = ["docker","run","-d","--name",container_name,"-p",f"{expose_port}:{internal_port}", image_tag]

    full_log = []
    try:
        proc = subprocess.Popen(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            bufsize=1,
            universal_newlines=True
        )

        for line in proc.stdout:
            full_log.append(line)

        proc.stdout.close()

    except Exception as e:
        full_log.append(f"Unexpected error during container run: {str(e)}\n")

    return ''.join(full_log) + diagnosis_sentence


def remove_container(container_name: str):
    client = docker.from_env()
    try:
        old = client.containers.get(container_name)
        old.remove(force=True)
    except docker.errors.NotFound:
        pass


@tool("container_exec_cmd_tool")
def container_exec_cmd_tool(container_name, command: str):
    """
       Execute a shell command inside an already running Docker container.

       Args:
           container_name: The name of the container.
           command: The command to execute
       """
    client = docker.from_env()
    try:
        container = client.containers.get(container_name)

        # Run the command with both stdout and stderr captured
        exit_code, output = container.exec_run(
            cmd=command,
            stdout=True,
            stderr=True,
            demux=False,  # If True: returns (stdout, stderr); if False: returns combined
            tty=False
        )

        output_text = output.decode(errors="ignore")  # prevent decode error
        return f"Exit code: {exit_code}\n\n Output:\n{output_text}" + diagnosis_sentence

    except NotFound:
        return f"Container '{container_name}' not found." + diagnosis_sentence
    except Exception as e:
        return f"Failed to execute command: {str(e)}" + diagnosis_sentence