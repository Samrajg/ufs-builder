# OS-specific command templates

# The placeholder {path} will be replaced with the actual file or directory path.

OS_COMMANDS = {
    "linux": {
        "dir": "mkdir -p '{path}'",
        "file": "touch '{path}'"
    },
    "macos": {
        # macOS uses the same commands as Linux for these operations
        "dir": "mkdir -p '{path}'",
        "file": "touch '{path}'"
    },
    "windows_cmd": {
        # Windows CMD commands
        # 'mkdir' creates intermediate directories by default, similar to 'mkdir -p'
        "dir": "mkdir \"{path}\"",
        # 'type nul >' is a common way to create an empty file in CMD
        "file": "type nul > \"{path}\""
    },
    "windows_powershell": {
        # PowerShell commands
        "dir": "New-Item -ItemType Directory -Path '{path}' -Force",
        "file": "New-Item -ItemType File -Path '{path}' -Force"
    }
}

def get_command(os_name: str, item_type: str) -> str:
    """
    Retrieves the command template for a given OS and item type (file/dir).

    Args:
        os_name: The target operating system (e.g., 'linux', 'windows_cmd').
        item_type: The type of item to create ('file' or 'directory').

    Returns:
        The command string template.

    Raises:
        ValueError: If the OS or item type is not supported.
    """
    try:
        # Normalize the OS name to lowercase to match the keys
        os_key = os_name.lower()
        if os_key not in OS_COMMANDS:
            raise ValueError(f"Unsupported OS: {os_name}")

        if item_type not in OS_COMMANDS[os_key]:
            raise ValueError(f"Unsupported item type '{item_type}' for OS {os_name}")

        return OS_COMMANDS[os_key][item_type]
    except KeyError as e:
        raise ValueError(f"Configuration missing for OS '{os_name}' or item type '{item_type}'.") from e
