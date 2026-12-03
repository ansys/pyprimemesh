# Copyright © 2026 Synopsys, Inc. and ANSYS, Inc. All rights reserved.
# SPDX-License-Identifier: MIT
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in all
# copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.

"""Module for general utilities of the project."""
import logging
import os
import shutil

# Required for process inspection.
import subprocess  # nosec B404
import uuid
from contextlib import contextmanager
from typing import Optional, Sequence, Union

import ansys.meshing.prime.internals.config as config
import ansys.meshing.prime.internals.defaults as defaults

_LOCAL_PORTS = []
_DOCKER_CLIENT = None


def _get_docker():
    """Get the docker module, importing it on first use.

    Raises
    ------
    ImportError
        If the 'docker' package is not installed.
    """
    try:
        import docker

        return docker
    except ImportError:
        raise ImportError(
            "Container operations require 'docker' package. "
            "Install the docker package using the command 'pip install docker'."
        ) from None


def _get_download_manager():
    """Get the DownloadManager class, importing it on first use.

    Raises
    ------
    ImportError
        If the 'ansys-tools-common' package is not installed.
    """
    try:
        from ansys.tools.common.example_download import DownloadManager

        return DownloadManager
    except ImportError:
        raise ImportError(
            "Downloading examples requires the 'ansys-tools-common' package. "
            "Install it using the command 'pip install ansys-tools-common'."
        ) from None


# Paths accepted by FileIO / lucid and normalized before they reach the server.
FileName = Union[str, os.PathLike]
FileNameList = Sequence[FileName]


def _make_stage_dirs(local_root: Optional[str] = None, container_root: Optional[str] = None):
    """Create a staging directory shared with the container for one file transfer.

    Examples are staged by base name, so parallel callers reading different copies
    of the same file would otherwise overwrite and delete each other's staged copy.
    Each transfer therefore gets a directory of its own.

    Parameters
    ----------
    local_root : str, optional
        Client-side directory to stage within. Defaults to the examples directory.
    container_root : str, optional
        Matching server-side directory. Defaults to the container examples directory.

    Returns
    -------
    tuple of str
        Client-side and server-side paths of the staging directory.
    """
    if local_root is None:
        local_root = defaults.get_examples_path()
    if container_root is None:
        container_root = defaults.get_examples_path_for_containers()
    stage_id = uuid.uuid4().hex
    stage_dir = os.path.join(local_root, stage_id)
    os.makedirs(stage_dir, exist_ok=True)
    return stage_dir, os.path.join(container_root, stage_id)


def to_path_str(file_name: FileName) -> str:
    """Convert a path-like object to a filesystem path string.

    Parameters
    ----------
    file_name : str, os.PathLike
        Path provided by the caller.

    Returns
    -------
    str
        Filesystem path as a string, suitable for JSON/gRPC and ``os.path``.

    Notes
    -----
    **This is a beta API**. **The behavior and implementation may change in future**.
    """
    return os.fspath(file_name)


def make_unique_container_name(name: str):
    """Make a unique container name.

    Parameters
    ----------
    name : str
        Original name prefix that is provided.

    Returns
    -------
    str
        Unique name with a numeric integer added as suffix.
    """
    return f'{name}-' + str(uuid.uuid4())


def to_camel_case(snake_str):
    """Transform snake_case string to camelCase.

    Parameters
    ----------
    snake_str : str
        snake_case string.

    Returns
    -------
    str
        String converted to camelCase.
    """
    components = snake_str.split('_')
    # We capitalize the first letter of each component except the first one
    # with the 'title' method and join them together.
    return components[0] + ''.join(x.title() for x in components[1:])


def get_child_processes(process):
    """Get child processes of a process.

    Parameters
    ----------
    process : int
        Process ID of the parent process.

    Returns
    -------
    List
        Process IDs of the processes.
    """
    children = []
    # Resolve full executable paths to avoid starting a process via a partial
    # path that could be hijacked through a manipulated PATH environment variable.
    pgrep_path = shutil.which('pgrep') or 'pgrep'
    ps_path = shutil.which('ps') or 'ps'
    cmd = subprocess.Popen(
        [pgrep_path, '-P', str(process)], stdout=subprocess.PIPE
    )  # nosec B603 - args are a resolved executable path and str(process); shell=False.
    out = cmd.stdout.read().decode("utf-8")
    cmd.wait()
    for pid in out.split("\n")[:1]:
        if pid.strip() == '':
            break
        ps_cmd = subprocess.Popen(
            [ps_path, '-o', 'cmd=', str(int(pid))], stdout=subprocess.PIPE
        )  # nosec B603 - args are a resolved executable path and an int-validated pid; shell=False.
        ps_out = ps_cmd.stdout.read().decode("utf-8")
        ps_cmd.wait()
        ps_parts = ps_out.split()
        if ps_parts and "AnsysPrimeServer" in ps_parts[0]:
            children.append(int(pid))
        else:
            children += get_child_processes(int(pid))
    return children


def terminate_process(process: subprocess):
    """Terminates a process.

    Parameters
    ----------
    process : subprocess
        Process to terminate.
    """
    import signal
    import sys

    if sys.platform.startswith('win32'):
        process.send_signal(signal.CTRL_BREAK_EVENT)
    else:
        for child in get_child_processes(process.pid):
            os.kill(child, signal.SIGTERM)

    if process.stdin is not None:
        process.stdin.close()
    if process.stdout is not None:
        process.stdout.close()
    if process.stderr is not None:
        process.stderr.close()
    process.terminate()
    process.wait()


def print_logs_before_command(logger: logging.Logger, command: str, args):
    """Print logs before running a command.

    Parameters
    ----------
    logger : logging.Logger
        Logger to print to.
    command : str
        Command to run.
    args : str
        Arguments of the command.
    """
    logger.info("Executing " + command)
    if logger.isEnabledFor(logging.DEBUG):
        logger.debug("Command: " + command)
        logger.debug("Args:")
        for key in args:
            logger.debug("    " + key + ":")
            val = args[key]
            printable_str = ""
            if hasattr(val, '__str__'):
                printable_str = val.__str__()
            elif type(val) == 'str':
                printable_str = val
            else:
                printable_str = str(val)
            for line in printable_str.splitlines():
                logger.debug("        " + line)
        logger.debug("")


def print_logs_after_command(logger: logging.Logger, command: str, ret):
    """Print logs after running a command.

    Parameters
    ----------
    logger : logging.Logger
        Logger to print to.
    command : str
        Command to run.
    ret : str
        Return type of the command.
    """
    logger.info("Finished " + command)
    if logger.isEnabledFor(logging.DEBUG):
        logger.debug("Return: ")
        printable_str = ""
        if hasattr(ret, '__str__'):
            printable_str = ret.__str__()
        elif type(ret) == 'str':
            printable_str = ret
        else:
            printable_str = str(ret)
        for line in printable_str.splitlines():
            logger.debug("        " + line)
        logger.debug("")


def print_beta_api_warning(logger: logging.Logger, command: str):
    """Print warning for beta API.

    Parameters
    ----------
    logger : logging.Logger
        Logger to print to.
    command : str
        Command to run.
    """
    if logger.isEnabledFor(logging.DEBUG):
        logger.debug(
            f"This {command} is a beta API. The behavior and implementation may change in future."
        )


@contextmanager
def capture_log_records(logger):
    """Context manager that tracks log records from the given logger.

    Records are captured passively via a filter and do not interfere
    with existing handlers. On exit the collected list is available
    through the value yielded.

    Parameters
    ----------
    logger : logging.Logger
        Logger to attach the collecting filter to.

    Yields
    ------
    list[dict]
        List of ``{'level': str, 'message': str}`` dicts, populated
        in-place as log records pass through.
    """
    collected = []

    def _collect(record):
        collected.append({'level': record.levelname, 'message': record.getMessage()})
        return True

    log_filter = logging.Filter()
    log_filter.filter = _collect
    logger.addFilter(log_filter)
    try:
        yield collected
    finally:
        logger.removeFilter(log_filter)


def launch_prime_github_container(
    mount_host: str = defaults.get_user_data_path(),
    mount_image: str = defaults.get_user_data_path_for_containers(),
    port: int = defaults.port(),
    name: str = "ansys-prime-server",
    version: Optional[str] = None,
    connection_type: Optional['config.ConnectionType'] = None,
):
    """Launch a container.

    Parameters
    ----------
    mount_host : str, optional
        IP address for the container to mount. The default is ``defaults.get_user_data_path()``.
    mount_image : str, optional
        Name of the path to the container to mount. The default is
        ``defaults.get_user_data_path_for_containers()``.
    port : int, optional
        Port to expose. The default is ``defaults.port()``.
    name : str, optional
        Name of the container. The default is ``"ansys-prime-server"``.
    version : str, optional
        Version of the container to retrieve. The default is ``None``.
    connection_type : config.ConnectionType, optional
        Type of connection to use. The default is ``None``, which defaults to
        ``config.ConnectionType.GRPC_SECURE``.

    Raises
    ------
    ValueError
        License is not available.
    """
    docker = _get_docker()
    license_file = os.environ.get('ANSYSLMD_LICENSE_FILE', None)
    image_name = os.environ.get('PYPRIMEMESH_IMAGE_NAME', 'ghcr.io/ansys/prime')
    if license_file is None:
        raise ValueError('Licensing information to launch container not found')
    if version is None:
        version = os.environ.get('PYPRIMEMESH_IMAGE_TAG', 'latest')
    # Prepare port mappings
    ports = {f'{port}/tcp': port}
    graphics_port = int(os.environ.get('PRIME_GRAPHICS_PORT', '0'))
    if graphics_port > 0:
        ports[f'{graphics_port}/tcp'] = graphics_port

    # Prepare volumes
    volumes = {mount_host: {'bind': mount_image, 'mode': 'rw'}}

    # Prepare environment variables
    environment = {'ANSYSLMD_LICENSE_FILE': license_file}

    # Prepare command arguments
    command = ['--port', str(port)]

    # Set default connection type if not provided
    if connection_type is None:
        connection_type = config.ConnectionType.GRPC_SECURE

    # Handle connection type
    if (
        connection_type == config.ConnectionType.GRPC_INSECURE
        or os.environ.get('PRIME_MODE', '').upper() == 'GRPC_INSECURE'
    ):
        command.append('--secure=no')

    # Create and start container using Docker Python library
    client = docker.from_env()
    full_image_name = f'{image_name}:{version}'
    container = client.containers.run(
        full_image_name,
        command=command,
        detach=True,
        remove=True,
        name=name,
        ports=ports,
        volumes=volumes,
        environment=environment,
    )

    # Wait for container to start and verify it's still running
    import time

    # Check for welcome message with timeout
    welcome_message = "Welcome to Ansys Prime Meshing"
    timeout = 60  # 1 minute timeout
    start_time = time.time()
    found_welcome = False

    while time.time() - start_time < timeout:
        # Reload container to get updated status
        container.reload()

        # Check if container is still running
        if container.status != 'running':
            logs = container.logs().decode('utf-8')
            print(f"\n{'='*80}")
            print(f"Docker container '{name}' logs:")
            print(f"{'='*80}")
            print(logs)
            print(f"{'='*80}\n")
            error_msg = (
                f"Container '{name}' failed to start or exited immediately. Check logs above."
            )
            raise RuntimeError(error_msg)

        # Get container logs
        logs = container.logs().decode('utf-8')

        # Check for welcome message
        if welcome_message in logs:
            found_welcome = True
            break

        # Wait a bit before checking again
        time.sleep(2)

    # If we didn't find the welcome message, raise an error
    if not found_welcome:
        error_msg = (
            f"Timeout waiting for Ansys Prime Server to start. "
            f"Expected to find '{welcome_message}' in logs within {timeout} seconds. "
            f"Check logs above."
        )
        raise TimeoutError(error_msg)


def stop_prime_github_container(name):
    """Stop a running container.

    Parameters
    ----------
    name : str
        Name of the container to stop.
    """
    docker = _get_docker()
    client = docker.from_env()
    try:
        container = client.containers.get(name)
        container.stop()
    except docker.errors.NotFound:
        pass  # Container doesn't exist, nothing to stop


@contextmanager
def file_read_context(model, file_name: FileName):
    """Upload context.

    Upload context to a model.

    Parameters
    ----------
    model : Model
        Model to upload the context to.
    file_name : str, os.PathLike
        Name of the file containing the context.

    Yields
    ------
    str
        File name of the context.
    """
    file_name = to_path_str(file_name)
    if config.file_existence_check_enabled() and not os.path.exists(file_name):
        raise FileNotFoundError(f'Given file name "{file_name}" is not found on local disk')
    if config.using_container():
        base_file_name = os.path.basename(file_name)
        stage_dir, container_dir = _make_stage_dirs()
        temp_file_name = os.path.join(stage_dir, base_file_name)
        shutil.copyfile(file_name, temp_file_name)
        container_file_name = os.path.join(container_dir, base_file_name)
        container_file_name = container_file_name.replace(os.path.sep, '/')
        try:
            yield container_file_name
        finally:
            shutil.rmtree(stage_dir, ignore_errors=True)
    elif config.has_pim():
        temp_file_name = os.path.basename(file_name)
        model.file_service.upload_file(file_name)
        yield temp_file_name
    else:
        yield file_name


def port_in_use(port, host=defaults.ip()):
    """Check if a port is in use on a given host.

    This method must actually check is is a "bind" of the port to the
    address. Just checking if a socket can be created is insufficient
    because it's possible to run into permission errors like this one:

    - An attempt was made to access a socket in a way forbidden by its
      access permissions.

    Parameters
    ----------
    port : int
        Port to check.
    host : str, optional
        IP address to check. The default is ``defaults.ip()``.

    Returns
    -------
    bool
        ``True`` if the port is in use, ``False`` if the port is available.
    """
    import socket

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        try:
            sock.bind((host, port))
            return False
        except:
            return True


def get_available_local_port(init_port: int = defaults.port()):
    """Get which ports are available and return the first one.

    Parameters
    ----------
    init_port : int, optional
        Port to start the search from. The default is ``defaults.port()```.

    Returns
    -------
    int
        First available port.
    """
    port = init_port
    import socket

    s = socket.socket()
    s.bind(("", 0))
    port = s.getsockname()[1]
    s.close()
    return port


@contextmanager
def file_read_context_list(model, file_names: FileNameList):
    """Upload context.

    Upload context to a model.

    Parameters
    ----------
    model : Model
        Model to upload context to.
    file_names : list of str or os.PathLike
        List of files with the context.

    Yields
    ------
    List[str]
        List of context files.
    """
    file_names = [to_path_str(file) for file in file_names]
    if config.file_existence_check_enabled():
        for file in file_names:
            if not os.path.exists(file):
                error_msg = f"File {file} given for read is missing from local disk."
                raise FileNotFoundError(error_msg)
    if config.using_container():
        base_names = [os.path.basename(file) for file in file_names]
        stage_dir, container_dir = _make_stage_dirs()
        temp_names = [os.path.join(stage_dir, base) for base in base_names]
        for file, temp in zip(file_names, temp_names):
            shutil.copyfile(file, temp)
        container_files = [os.path.join(container_dir, base) for base in base_names]
        container_files = [file.replace(os.path.sep, '/') for file in container_files]
        try:
            yield container_files
        finally:
            shutil.rmtree(stage_dir, ignore_errors=True)
    elif config.has_pim():
        temp_files = [os.path.basename(file) for file in file_names]
        for file in file_names:
            model.file_service.upload_file(file)
        yield temp_files
    else:
        yield file_names


@contextmanager
def file_write_context(model, file_name: FileName):
    """Download context.

    Download context from a model and write it to a local file.

    Parameters
    ----------
    model : Model
        Model to download context from.
    file_name : str, os.PathLike
        Name of the file to write the context to.

    Yields
    ------
    str
        Name of the file to which context has been written.
    """
    file_name = to_path_str(file_name)
    if config.using_container():
        base_file_name = os.path.basename(file_name)
        stage_dir, container_dir = _make_stage_dirs(
            defaults.get_output_path(), defaults.get_output_path_for_containers()
        )
        temp_file_name = os.path.join(container_dir, base_file_name)
        temp_file_name = temp_file_name.replace(os.path.sep, '/')
        try:
            yield temp_file_name
            # Copy what the server wrote to the directory which was asked
            shutil.copyfile(os.path.join(stage_dir, base_file_name), file_name)
        finally:
            shutil.rmtree(stage_dir, ignore_errors=True)
    elif config.has_pim():
        temp_file_name = os.path.basename(file_name)
        file_dir = os.path.dirname(file_name)
        yield temp_file_name
        model.file_service.download_file(temp_file_name, file_dir)
    else:
        yield file_name
