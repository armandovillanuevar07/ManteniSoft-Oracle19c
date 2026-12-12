
from datetime import date

from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    current_app
)

from sqlalchemy.exc import IntegrityError

from app.models import (
    db,
    ESTADO_PENDIENTE,
    ESTADO_COMPLETADO
)

main = Blueprint('main', __name__)


@main.route('/')
def inicio():
    equipo_service = current_app.extensions['equipo_service']
    mantenimiento_service = current_app.extensions['mantenimiento_service']

    total_equipos = equipo_service.contar()
    indicadores = mantenimiento_service.obtener_indicadores()

    return render_template(
        'index.html',
        total_equipos=total_equipos,
        total_mantenimientos=indicadores['total_mantenimientos'],
        pendientes=indicadores['pendientes'],
        completados=indicadores['completados'],
        vencidos=indicadores['vencidos']
    )


@main.route('/equipos', methods=['GET', 'POST'])
def equipos():
    equipo_service = current_app.extensions['equipo_service']

    if request.method == 'POST':
        try:
            equipo_service.registrar(request.form)
            flash('Equipo registrado correctamente.', 'success')

        except ValueError as error:
            flash(str(error), 'error')

        except IntegrityError:
            db.session.rollback()
            flash('Ya existe un equipo con ese código.', 'error')

        return redirect(url_for('main.equipos'))

    lista_equipos = equipo_service.listar()

    return render_template(
        'equipos.html',
        equipos=lista_equipos
    )


@main.route('/mantenimientos', methods=['GET', 'POST'])
def mantenimientos():
    equipo_service = current_app.extensions['equipo_service']
    mantenimiento_service = current_app.extensions['mantenimiento_service']

    if request.method == 'POST':
        try:
            mantenimiento_service.programar(request.form)
            flash('Mantenimiento programado correctamente.', 'success')

        except ValueError as error:
            flash(str(error), 'error')

        return redirect(url_for('main.mantenimientos'))

    lista_equipos = equipo_service.listar()
    lista_mantenimientos = mantenimiento_service.listar()

    return render_template(
        'mantenimientos.html',
        equipos=lista_equipos,
        mantenimientos=lista_mantenimientos
    )


@main.route('/mantenimientos/<int:id>/completar', methods=['POST'])
def completar_mantenimiento(id):
    mantenimiento_service = current_app.extensions['mantenimiento_service']

    try:
        mantenimiento_service.completar(id)
        flash('Mantenimiento marcado como completado.', 'success')

    except ValueError as error:
        flash(str(error), 'error')

    return redirect(url_for('main.mantenimientos'))


@main.route('/seguimiento')
def seguimiento():
    mantenimiento_service = current_app.extensions['mantenimiento_service']

    hoy = date.today()
    filtro_estado = request.args.get('estado', 'Todos')

    filtros_validos = [
        'Todos',
        ESTADO_PENDIENTE,
        ESTADO_COMPLETADO,
        'Vencido'
    ]

    if filtro_estado not in filtros_validos:
        filtro_estado = 'Todos'

    lista_mantenimientos = mantenimiento_service.listar_seguimiento(
        filtro_estado
    )

    return render_template(
        'seguimiento.html',
        mantenimientos=lista_mantenimientos,
        filtro_estado=filtro_estado,
        hoy=hoy
    )
