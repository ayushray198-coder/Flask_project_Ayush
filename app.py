from flask import Flask

from routes.api_routes import api_bp
from routes.form_routes import form_bp

app = Flask(__name__)
app.register_blueprint(api_bp)
app.register_blueprint(form_bp)

if __name__ == "__main__":
    # Debug mode is for local development only.
    app.run(debug=True)
