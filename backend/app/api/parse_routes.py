from flask import Blueprint, request, jsonify

# Import the service we created earlier
from ..services.parser_service import parse_text_to_tree

# Create a Blueprint object. A blueprint is a way to organize a group of related views.
# The first argument is the blueprint's name.
# The second argument is the import name, which is usually __name__.
parse_bp = Blueprint('parse', __name__)

@parse_bp.route('/parse/text', methods=['POST'])
def handle_parse_text():
    """
    API endpoint to parse a raw text string into a folder structure tree.
    Expects a JSON payload with a "text" key.
    Example: { "text": "project/\n├── src/\n│   └── main.py" }
    """
    # Get the JSON data from the request body
    data = request.get_json()

    # --- Input Validation ---
    if not data or 'text' not in data:
        return jsonify({"error": "Missing 'text' field in request body"}), 400

    text_to_parse = data['text']

    if not isinstance(text_to_parse, str) or not text_to_parse.strip():
        return jsonify({"error": "The 'text' field must be a non-empty string."}), 400

    # --- Business Logic ---
    try:
        # Call our service to do the actual parsing
        result = parse_text_to_tree(text_to_parse)
        return jsonify(result), 200

    except Exception as e:
        # Catch any unexpected errors from the service
        # Log the error for debugging purposes
        # (In a real app, you'd use a proper logger)
        print(f"Error during parsing: {e}")
        return jsonify({"error": "An internal error occurred during parsing."}), 500
