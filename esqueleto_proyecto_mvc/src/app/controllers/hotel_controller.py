from flask import Blueprint, render_template, request, redirect, url_for, flash
import uuid
import os
import json
from app.models.gestor_hotel import GestorHotel
from app.models.habitacion import HabitacionBase
from app.models.cliente import Cliente
from app.models.reserva import Reserva
from app.models.excepciones import DatosInvalidosError

hotel_bp = Blueprint('hotel', __name__)


def _cargar_todos(clase_modelo):
    """Obtiene todos los registros guardados desde persistencia o desde data/<coleccion>/."""
    if hasattr(clase_modelo, 'get_all'):
        return clase_modelo.get_all()

    coleccion = clase_modelo.nombre_coleccion()
    ruta_dir = os.path.join('src', 'app', 'data', coleccion)

    if os.path.isdir(ruta_dir):
        resultados = []
        for archivo in os.listdir(ruta_dir):
            if archivo.endswith('.json'):
                with open(os.path.join(ruta_dir, archivo), 'r', encoding='utf-8') as f:
                    resultados.append(clase_modelo.from_dict(json.load(f)))
        return resultados
    return []


@hotel_bp.route('/')
def index():
    """Renderiza la página principal con las habitaciones y clientes registrados."""
    habitaciones = _cargar_todos(HabitacionBase)
    clientes = _cargar_todos(Cliente)
    return render_template('index.html', habitaciones=habitaciones, clientes=clientes)


@hotel_bp.route('/habitaciones/crear', methods=['POST'])
def crear_habitacion():
    """Procesa el formulario para registrar una habitación mediante HabitacionFactory."""
    try:
        tipo = request.form.get('tipo')
        numero = request.form.get('numero')
        precio = request.form.get('precio')
        capacidad = request.form.get('capacidad')

        precio_val = float(precio) if precio else None
        capacidad_val = int(capacidad) if capacidad else None

        GestorHotel.registrar_habitacion(tipo, numero, precio_val, capacidad_val)
        flash(f'Habitación {numero} ({tipo}) creada con éxito.', 'success')
    except (DatosInvalidosError, ValueError) as e:
        flash(f'Error al crear la habitación: {str(e)}', 'error')
    return redirect(url_for('hotel.index'))


@hotel_bp.route('/clientes/crear', methods=['POST'])
def crear_cliente():
    """Procesa el formulario para registrar un nuevo huésped en el sistema."""
    try:
        id_cliente = str(uuid.uuid4())[:6]
        nombre = request.form.get('nombre')
        documento = request.form.get('documento')
        email = request.form.get('email')

        GestorHotel.registrar_cliente(id_cliente, nombre, documento, email)
        flash(f'Cliente {nombre} registrado correctamente (ID: {id_cliente}).', 'success')
    except DatosInvalidosError as e:
        flash(f'Error al registrar cliente: {str(e)}', 'error')
    return redirect(url_for('hotel.index'))


@hotel_bp.route('/reservas/crear', methods=['POST'])
def crear_reserva():
    """Crea una reserva con fechas de entrada/salida aplicando Facade, Decorator y Strategy."""
    try:
        id_reserva = f"RES-{str(uuid.uuid4())[:5].upper()}"
        id_cliente = request.form.get('id_cliente')
        numero_habitacion = request.form.get('numero_habitacion')
        fecha_entrada = request.form.get('fecha_entrada')
        fecha_salida = request.form.get('fecha_salida')
        tipo_tarifa = request.form.get('tipo_tarifa', 'normal')

        incluir_desayuno = bool(request.form.get('incluir_desayuno'))
        incluir_spa = bool(request.form.get('incluir_spa'))

        reserva = GestorHotel.crear_reserva(
            id_reserva=id_reserva,
            id_cliente=id_cliente,
            numero_habitacion=numero_habitacion,
            fecha_entrada=fecha_entrada,
            fecha_salida=fecha_salida,
            tipo_tarifa=tipo_tarifa,
            incluir_desayuno=incluir_desayuno,
            incluir_spa=incluir_spa
        )
        flash(
            f'¡Reserva {id_reserva} confirmada! Total: ${reserva.calcular_total_final():,.0f}',
            'success'
        )
    except (DatosInvalidosError, ValueError) as e:
        flash(f'No se pudo realizar la reserva: {str(e)}', 'error')
    except Exception as e:
        flash(f'Error inesperado: {str(e)}', 'error')
    return redirect(url_for('hotel.ver_reservas'))


@hotel_bp.route('/reservas')
def ver_reservas():
    """Muestra la lista de todas las reservas registradas en el sistema."""
    reservas = _cargar_todos(Reserva)
    return render_template('reservas.html', reservas=reservas)
