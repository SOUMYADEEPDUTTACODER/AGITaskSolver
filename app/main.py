from flask import Flask, render_template
from app.routes import arc_bp
import os

# Set the frontend folder path for templates
template_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '../frontend'))

app = Flask(__name__, template_folder=template_dir)

# Register blueprint for API routes
app.register_blueprint(arc_bp, url_prefix="/api")

@app.route("/")
def index():
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
