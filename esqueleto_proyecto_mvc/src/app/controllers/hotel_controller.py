from flask import Blueprint, render_template, request, redirect, url_for, flash
import uuid
from app.models.gestor_hotel import GestorHotel
from app.models.habitacion import HabitacionBase
from app.models.cliente import Cliente
from app.models.reserva import Reserva
from app.models.excepciones import DatosInvalidosError

hotel_bp = Blueprint('hotel', __name__)

@hotel_bp.route('/')
def index():
    """Página principal con el listado de habitaciones y formulario de reserva."""
    # Nota: verifica en persistencia.py si el método es load_all() o get_all()
    habitaciones = HabitacionBase.load_all() if hasattr(HabitacionBase, 'load_all') else []
    clientes = Cliente.load_all() if hasattr(Cliente, 'load_all') else []
    return render_template('index.html', habitaciones=habitaciones, clientes=clientes)

@hotel_bp.route('/habitaciones/crear', methods=['POST'])
def crear_habitacion():
    """Usa el patrón Factory a través del Facade para crear habitaciones."""
    try:
        tipo = request.form.get('tipo')          # "estandar", "suite", "familiar"
        numero = request.form.get('numero')
        precio = request.form.get('precio')
        capacidad = request.form.get('capacidad')

        # Convertir precio y capacidad solo si el usuario los escribió (si no, Factory usa valores por defecto)
        precio_val = float(precio) if precio else None
        capacidad_val = int(capacidad) if capacidad else None

        GestorHotel.registrar_habitacion(tipo, numero, precio_val, capacidad_val)
        flash(f'Habitación {numero} ({tipo}) registrada correctamente.', 'success')
    except (DatosInvalidosError, ValueError) as e:
        flash(f'Error al crear habitación: {str(e)}', 'error')
    return redirect(url_for('hotel.index'))

@hotel_bp.route('/clientes/crear', methods=['POST'])
def crear_cliente():
    """Registra un nuevo huésped en el sistema."""
    try:
        id_cliente = str(uuid.uuid4())[:6]
        nombre = request.form.get('nombre')
        documento = request.form.get('documento')
        email = request.form.get('email')

        GestorHotel.registrar_cliente(id_cliente, nombre, documento, email)
        flash(f'Cliente {nombre} registrado con ID: {id_cliente}.', 'success')
    except DatosInvalidosError as e:
        flash(f'Error al registrar cliente: {str(e)}', 'error')
    return redirect(url_for('hotel.index'))

@hotel_bp.route('/reservas/crear', methods=['POST'])
def crear_reserva():
    """Ejecuta Facade + Decorator (servicios) + Strategy (tarifas)."""
    try:
        id_reserva = f"RES-{str(uuid.uuid4())[:5].upper()}"
        id_cliente = request.form.get('id_cliente')
        numero_habitacion = request.form.get('numero_habitacion')
        dias = int(request.form.get('dias', 1))
        tipo_tarifa = request.form.get('tipo_tarifa') # "normal", "infantil", "mayordomo"
        
        # Checkboxes HTML (si se marcan devuelven 'on', si no None)
        incluir_desayuno = bool(request.form.get('incluir_desayuno'))
        incluir_spa = bool(request.form.get('incluir_spa'))

        reserva = GestorHotel.crear_reserva(
            id_reserva=id_reserva,
            id_cliente=id_cliente,
            numero_habitacion=numero_habitacion,
            dias=dias,
            tipo_tarifa=tipo_tarifa,
            incluir_desayuno=incluir_desayuno,
            incluir_spa=incluir_spa
        )
        flash(f'¡Reserva {id_reserva} creada! Total a pagar: ${reserva.calcular_total_final():,.0f}', 'success')
    except (DatosInvalidosError, ValueError) as e:
        flash(f'No se pudo crear la reserva: {str(e)}', 'error')
    except Exception as e:
        flash(f'Error inesperado: {str(e)}', 'error')
    return redirect(url_for('hotel.ver_reservas'))

@hotel_bp.route('/reservas')
def ver_reservas():
    """Muestra el historial de reservas guardadas en JSON."""
    reservas = Reserva.load_all() if hasattr(Reserva, 'load_all') else []
    return render_template('reservas.html', reservas=reservas)
