import os
import sys
from flask import Flask

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SRC_DIR = os.path.join(BASE_DIR, 'src')
if SRC_DIR not in sys.path:
    sys.path.insert(0, SRC_DIR)

from app.controllers.hotel_controller import hotel_bp

template_dir = os.path.join(SRC_DIR, 'app', 'views', 'templates')
static_dir = os.path.join(SRC_DIR, 'app', 'static')

app = Flask(__name__, template_folder=template_dir, static_folder=static_dir)
app.secret_key = 'clave_secreta_hotel_poo_unal'

app.register_blueprint(hotel_bp)

if __name__ == '__main__':
    app.run(debug=True)
