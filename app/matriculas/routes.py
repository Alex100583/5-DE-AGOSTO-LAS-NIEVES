from flask import Blueprint, render_template, request, redirect, url_for
from app import db
from app.models.models import Estudiante, Nivel, Matricula, AsignacionCurso, EstudianteMatricula, Curso

matriculas_bp = Blueprint('matriculas', __name__, url_prefix='/matriculas')

# ───────────────
# Listar matrículas
# ───────────────
@matriculas_bp.route('/')
def index():
    matriculas = Matricula.query.all()
    return render_template('matriculas/index.html', matriculas=matriculas)

# ───────────────
# Nueva matrícula
# ───────────────
@matriculas_bp.route('/nuevo', methods=['GET', 'POST'])
def nuevo():
    estudiantes = Estudiante.query.all()
    niveles = Nivel.query.all()

    if request.method == 'POST':
        estudiante_id = request.form['estudiante']
        nivel_id = request.form['nivel']
        año = request.form['año']

        # Crear la matrícula
        matricula = Matricula(
            estudiante_id=estudiante_id,
            nivel_id=nivel_id,
            año=año
        )
        db.session.add(matricula)
        db.session.commit()

        # Asignar automáticamente cursos del nivel al estudiante
        cursos_asignados = AsignacionCurso.query.filter_by(nivel_id=nivel_id).all()
        for ac in cursos_asignados:
            estudiante_curso = EstudianteMatricula(
                matricula_id=matricula.id,
                curso_id=ac.curso_id
            )
            db.session.add(estudiante_curso)

        db.session.commit()
        return redirect(url_for('matriculas.index'))

    return render_template('matriculas/nuevo.html', estudiantes=estudiantes, niveles=niveles)
