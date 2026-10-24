import os
import sys

# Add the parent directory of backend to Python path
parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(parent_dir)

if __name__ == "__main__":
    from backend.api.app import create_app

    app = create_app()
    app.run(debug=os.getenv('FLASK_DEBUG') == '1',
            host=os.getenv('HOST', '127.0.0.1'),
            port=int(os.getenv('PORT', '5000')))
