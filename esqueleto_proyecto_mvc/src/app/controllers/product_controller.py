from flask import Blueprint, request, render_template, redirect, url_for
from src.app.models.product import Product
import uuid

product_bp = Blueprint('product', __name__)


@product_bp.route("/products")
def index():
    products = Product.get_all()
    return render_template("products/lista_productos.html", products=products)


@product_bp.route("/products/formulario")
def formulario():
    return render_template("products/formulario_producto.html")


@product_bp.route("/products/procesar", methods=["POST"])
def procesar():
    name = request.form["name"]
    price = request.form.get("price")
    description = request.form.get("description", "")

    # Crear y guardar el producto
    product_id = str(uuid.uuid4())[:8]
    product = Product(
        product_id=product_id,
        name=name,
        price=float(price),
        description=description
    )
    product.save()

    return redirect(url_for('product.index'))
