from typing import List, Dict, Any

def build_tree_from_lines(lines: List[str]) -> List[Dict[str, Any]]:
    """
    Builds a hierarchical tree from a list of indented lines.

    Args:
        lines: A list of strings, where indentation determines hierarchy.

    Returns:
        A list of dictionaries representing the root nodes of the tree.
    """
    stack = []
    tree = []
    prev_indent_level = -1

    for line in lines:
        if not line.strip():
            continue  # Skip empty lines

        # Determine the indentation level by counting leading spaces
        # This assumes a consistent indentation style (e.g., 2 or 4 spaces)
        indent_level = len(line) - len(line.lstrip(' '))
        
        # Sanitize the name by removing tree characters and trimming whitespace
        name = line.strip().replace('├── ', '').replace('└── ', '').replace('│   ', '')

        node = {
            'name': name,
            'type': 'directory', # Default to directory, will be updated later
            'children': []
        }

        # Determine the parent based on indentation
        if indent_level == 0:
            # This is a root-level node
            tree.append(node)
            stack = [node]
        elif indent_level > prev_indent_level:
            # This is a child of the last node on the stack
            parent = stack[-1]
            parent['children'].append(node)
            stack.append(node)
        else:
            # This is a sibling or a higher-level node
            # Pop from the stack until we find the correct parent
            while len(stack) > indent_level:
                stack.pop()
            parent = stack[-1]
            parent['children'].append(node)
            stack.append(node)
            
        prev_indent_level = indent_level

    return tree
