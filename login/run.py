import sys
import os
from pathlib import Path

# Adiciona o diretório do projeto ao Python path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

# Importa diretamente os módulos
from flask import Flask
from extensions import db, login_manager
from routes.auth_routes import auth_bp
from routes.dashboard_routes import dashboard_bp
from models.user_model import User

# Cria a aplicação
app = Flask(__name__)
app.config['SECRET_KEY'] = 'troque_essa_chave'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATION'] = False

db.init_app(app)
login_manager.init_app(app)
login_manager.login_view = 'auth.login'

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

app.register_blueprint(auth_bp)
app.register_blueprint(dashboard_bp)

@app.route('/')
def index():
    from flask import redirect, url_for
    return redirect(url_for('auth.login'))

with app.app_context():
    db.create_all()

if __name__ == '__main__':
    app.run(debug=True)

