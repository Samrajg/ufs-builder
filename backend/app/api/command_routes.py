from flask import Blueprint, request, jsonify

# Import the service we created in the previous step
from ..services.command_service import generate_commands_from_tree

# Create a Blueprint for command-related routes
command_bp = Blueprint('command', __name__)

@command_bp.route('/commands/generate', methods=['POST'])
def handle_generate_commands():
    """
    API endpoint to generate OS-specific commands from a folder structure tree.
    Expects a JSON payload with "tree" and "os" keys.
    Example:
    {
        "tree": [ { "name": "my-project", "type": "directory", "children": [...] } ],
        "os": "linux"
    }
    """
    # Get the JSON data from the request body
    data = request.get_json()

    # --- Input Validation ---
    if not data:
        return jsonify({"error": "Request body must be JSON."}), 400

    if 'tree' not in data or 'os' not in data:
        return jsonify({"error": "Missing 'tree' or 'os' field in request body."}), 400

    tree = data['tree']
    os_name = data['os']

    if not isinstance(tree, list) or not tree:
        return jsonify({"error": "The 'tree' field must be a non-empty list."}), 400

    if not isinstance(os_name, str) or not os_name.strip():
        return jsonify({"error": "The 'os' field must be a non-empty string."}), 400

    # --- Business Logic ---
    try:
        # Call our service to generate the commands
        commands = generate_commands_from_tree(tree, os_name)
        return jsonify({"commands": commands}), 200

    except ValueError as e:
        # Catch errors raised by our service, like an unsupported OS
        return jsonify({"error": str(e)}), 400
    except Exception as e:
        # Catch any other unexpected errors
        print(f"Error during command generation: {e}")
        return jsonify({"error": "An internal error occurred while generating commands."}), 500