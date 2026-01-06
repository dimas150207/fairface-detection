import os
from app.app import app

if __name__ == "__main__":
    # For local development with Waitress on Windows
    from waitress import serve
    print("Starting production server on http://localhost:5000")
    serve(app, host="0.0.0.0", port=5000)
