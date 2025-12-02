from flask import Blueprint, render_template, request, redirect, url_for
from datetime import datetime

estudiantes_bp = Blueprint('estudiantes', __name__, url_prefix='/estudiantes')

# Importar db y modelos **después de crear blueprint**
from app import db
from app.models.models import Estudiante

@estudiantes_bp.route('/')
def index():
    estudiantes = Estudiante.query.all()
    return render_template('estudiantes/index.html', estudiantes=estudiantes)

@estudiantes_bp.route('/nuevo', methods=['GET', 'POST'])
def nuevo():
    if request.method == 'POST':
        nombres = request.form['nombres']
        apellidos = request.form['apellidos']
        cedula = request.form['cedula']
        fecha_nacimiento = datetime.strptime(request.form['fecha_nacimiento'], '%Y-%m-%d').date()
       ## fecha_nacimiento = request.form['fecha_nacimiento']
        direccion = request.form['direccion']
        telefono = request.form['telefono']

        est = Estudiante(
            nombres=nombres,
            apellidos=apellidos,
            cedula=cedula,
            fecha_nacimiento=fecha_nacimiento,
            direccion=direccion,
            telefono=telefono
        )
        db.session.add(est)
        db.session.commit()
        return redirect(url_for('estudiantes.index'))

    return render_template('estudiantes/nuevo.html')
