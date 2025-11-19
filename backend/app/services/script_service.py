from typing import List
from ..services.command_service import generate_commands_from_tree

def create_script_content(tree: List[dict], os_name: str) -> str:
    """
    Creates the content for a runnable script file based on the OS.

    Args:
        tree: The hierarchical JSON tree of the folder structure.
        os_name: The target operating system (e.g., 'linux', 'windows_cmd').

    Returns:
        A string containing the full content of the script file.
    """
    # First, generate the list of commands using our existing service
    commands = generate_commands_from_tree(tree, os_name)

    # Add the appropriate header and join the commands
    if os_name in ['linux', 'macos']:
        # For shell scripts (.sh)
        header = "#!/bin/bash\n"
        # Add a command to make the script executable on Linux/macOS
        commands.append("\n# Make this script executable\n# chmod +x setup.sh")
        return header + "\n".join(commands)

    elif os_name == 'windows_cmd':
        # For Windows batch files (.bat)
        header = "@echo off\n"
        # Add a pause at the end so the user can see the output
        commands.append("\npause")
        return header + "\n".join(commands)

    elif os_name == 'windows_powershell':
        # For PowerShell scripts (.ps1)
        header = "# PowerShell script to create project structure\n"
        # Add a command to keep the window open after execution
        commands.append("\nRead-Host -Prompt 'Press Enter to exit'")
        return header + "\n".join(commands)
    
    else:
        # Fallback for unsupported OS
        raise ValueError(f"Script generation is not supported for OS: {os_name}")
