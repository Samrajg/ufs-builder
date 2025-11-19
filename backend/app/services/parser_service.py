from typing import Dict, Any
from ..utils.tree_builder import build_tree_from_lines

def parse_text_to_tree(text: str) -> Dict[str, Any]:
    """
    Parses a raw text representation of a folder structure into a structured JSON tree.

    Args:
        text: The raw text string, typically from a `tree` command or AI output.

    Returns:
        A dictionary containing the structured tree.
    """
    if not text or not text.strip():
        return {"tree": [], "message": "Input text is empty."}

    # Split the text into individual lines
    lines = text.strip().split('\n')

    # Build the tree from the lines
    tree = build_tree_from_lines(lines)

    # Post-process to distinguish between files and directories
    _classify_nodes(tree)

    return {"tree": tree}

def _classify_nodes(nodes: list):
    """
    Recursively traverses the tree to classify nodes as 'file' or 'directory'.
    A node is a file if it has no children and its name contains a dot.
    """
    for node in nodes:
        if not node['children']:
            # It's a leaf node. Check if it's a file.
            # A simple heuristic: if it has a dot, it's likely a file.
            if '.' in node['name']:
                node['type'] = 'file'
            else:
                node['type'] = 'directory'
        else:
            # It has children, so it must be a directory.
            node['type'] = 'directory'
            # Recurse into children
            _classify_nodes(node['children'])
