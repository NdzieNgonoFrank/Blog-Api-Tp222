from flask import Flask, send_from_directory
from flask_restx import Api
from flask_cors import CORS
from models import db
from routes import register_routes
import os

# ─── Configuration ────────────────────────────────────────────────────────────

app = Flask(__name__, static_folder='static')
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///blog.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

CORS(app)
db.init_app(app)

api = Api(
    app,
    version='1.0',
    title='Blog API',
    description='API backend pour un blog simple — CRUD Articles avec recherche',
    doc='/swagger'
)

register_routes(api)

# ─── Route pour l'interface web ───────────────────────────────────────────────

@app.route('/')
def index():
    return send_from_directory('static', 'index.html')

# ─── Initialisation ───────────────────────────────────────────────────────────

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        print("✅ Base de données initialisée (blog.db)")
        print("📖 Swagger UI : http://localhost:5000/swagger")
        print("🌐 Interface web : http://localhost:5000")
    app.run(debug=True, port=5000)
