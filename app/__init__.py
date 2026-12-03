from flask import Flask
from pathlib import Path

def create_app():
    app = Flask(__name__)
    app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024
    app.config["UPLOAD_FOLDER"] = str(Path(app.root_path).parent / "data" / "uploads")
    Path(app.config["UPLOAD_FOLDER"]).mkdir(parents=True, exist_ok=True)
    from app.routes import main
    app.register_blueprint(main)
    return app
