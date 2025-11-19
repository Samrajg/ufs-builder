from flask import Blueprint, request, Response, jsonify

# Import the service we just created
from ..services.script_service import create_script_content

# Create a Blueprint for script-related routes
script_bp = Blueprint('script', __name__)

@script_bp.route('/script/download', methods=['POST'])
def handle_download_script():
    """
    API endpoint to generate and download a runnable script file.
    Expects a JSON payload with "tree" and "os" keys.
    Returns the script file as a downloadable attachment.
    """
    # Get the JSON data from the request body
    data = request.get_json()

    # --- Input Validation (same as the command route) ---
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
        # Generate the script content using our service
        script_content = create_script_content(tree, os_name)

        # Determine the filename and MIME type based on the OS
        if os_name in ['linux', 'macos']:
            filename = "setup.sh"
            mimetype = "application/x-sh"
        elif os_name == 'windows_cmd':
            filename = "setup.bat"
            mimetype = "text/plain"
        elif os_name == 'windows_powershell':
            filename = "setup.ps1"
            mimetype = "text/plain"
        else:
            # This should not be reached if the service raises an error first
            return jsonify({"error": f"Unsupported OS for script download: {os_name}"}), 400

        # Create a Flask Response object to send the file
        response = Response(
            response=script_content,
            status=200,
            mimetype=mimetype
        )
        
        # Set the Content-Disposition header to trigger a download in the browser
        response.headers["Content-Disposition"] = f"attachment; filename={filename}"
        
        return response

    except ValueError as e:
        # Catch errors raised by our service
        return jsonify({"error": str(e)}), 400
    except Exception as e:
        # Catch any other unexpected errors
        print(f"Error during script generation: {e}")
        return jsonify({"error": "An internal error occurred while generating the script."}), 500
