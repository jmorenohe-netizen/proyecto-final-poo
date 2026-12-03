from flask import (
    Blueprint, request, render_template, redirect, url_for, session, flash
)
from src.app.models.user import User
import uuid

user_bp = Blueprint('user', __name__)


@user_bp.route("/users")
def index():
    users = User.get_all()
    return render_template("users/lista_usuarios.html", users=users)


@user_bp.route("/users/formulario")
def formulario():
    return render_template("users/formulario_ejemplo.html")


@user_bp.route("/procesar", methods=["POST"])
def procesar():
    nombre = request.form["nombre"]
    edad = request.form.get("edad")
    email = request.form.get("email", f"{nombre.lower()}@example.com")

    # Crear y guardar el usuario
    user_id = str(uuid.uuid4())[:8]
    user = User(user_id=user_id, name=nombre, email=email, edad=edad)
    user.save()

    return redirect(url_for('user.index'))


@user_bp.route("/login")
def login():
    return render_template("users/login.html")


@user_bp.route("/login", methods=["POST"])
def login_post():
    email = request.form.get("email")
    password = request.form.get("password")

    user = User.find_by_email(email)

    if user and user.check_password(password):
        session['user_id'] = user.user_id
        session['user_name'] = user.name
        return redirect(url_for('index'))
    else:
        return render_template(
            "users/login.html",
            error="Email o contraseña incorrectos"
        )


@user_bp.route("/registro")
def registro():
    return render_template("users/registro.html")


@user_bp.route("/registro", methods=["POST"])
def registro_post():
    nombre = request.form["nombre"]
    email = request.form["email"]
    password = request.form["password"]
    edad = request.form.get("edad")

    # Verificar si el email ya existe
    if User.find_by_email(email):
        return render_template(
            "users/registro.html",
            error="El email ya está registrado"
        )

    # Crear y guardar el usuario
    user_id = str(uuid.uuid4())[:8]
    hashed_password = User.hash_password(password)
    user = User(
        user_id=user_id,
        name=nombre,
        email=email,
        edad=edad,
        password=hashed_password
    )
    user.save()

    # Iniciar sesión automáticamente
    session['user_id'] = user.user_id
    session['user_name'] = user.name

    return redirect(url_for('index'))


@user_bp.route("/logout")
def logout():
    session.clear()
    return redirect(url_for('index'))
