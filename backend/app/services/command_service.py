from typing import List, Dict, Any
from ..utils.os_mappings import get_command

def generate_commands_from_tree(tree: List[Dict[str, Any]], os_name: str) -> List[str]:
    """
    Generates a list of OS-specific commands from a folder structure tree.

    Args:
        tree: The hierarchical JSON tree of the folder structure.
        os_name: The target operating system (e.g., 'linux', 'windows_cmd').

    Returns:
        A list of command strings in the correct order of execution.
    """
    commands = []
    for node in tree:
        _traverse_and_generate(node, "", os_name, commands)
    return commands

def _traverse_and_generate(node: Dict[str, Any], current_path: str, os_name: str, commands: List[str]):
    """
    Recursively traverses the tree and generates commands for each node.

    Args:
        node: The current node in the tree.
        current_path: The path to the parent of the current node.
        os_name: The target operating system.
        commands: The list to which generated commands are appended.
    """
    # Sanitize the node name to remove any trailing slashes from the input
    node_name = node['name'].rstrip('/\\')
    
    # Construct the full path for the current node
    # os.path.join is not used here because we are generating commands for
    # different OSes, and we want to use forward slashes for consistency.
    full_path = f"{current_path}/{node_name}" if current_path else node_name

    node_type = node.get('type', 'directory')

    # Generate the command for the current node (file or directory)
    try:
        command_template = get_command(os_name, node_type)
        command = command_template.format(path=full_path)
        commands.append(command)
    except ValueError as e:
        # If an OS or type is not supported, we can either raise an error
        # or log it and skip. For now, we'll re-raise it.
        print(f"Error: {e}")
        raise e

    # Recurse into children if they exist
    children = node.get('children', [])
    if children:
        for child_node in children:
            _traverse_and_generate(child_node, full_path, os_name, commands)
