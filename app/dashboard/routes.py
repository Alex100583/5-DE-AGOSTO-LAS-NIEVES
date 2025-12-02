from flask import Blueprint, render_template
from app import db
from app.models.models import Estudiante, Nivel, Curso, Matricula, AsignacionCurso
from sqlalchemy import func

dashboard_bp = Blueprint('dashboard', __name__, url_prefix='/dashboard')

@dashboard_bp.route('/')
def index():

    total_estudiantes = Estudiante.query.count()
    total_niveles = Nivel.query.count()
    total_cursos = Curso.query.count()

    estudiantes_por_nivel = (
        db.session.query(Nivel.nombre, func.count(Matricula.id))
        .join(Matricula, Matricula.nivel_id == Nivel.id, isouter=True)
        .group_by(Nivel.id)
        .all()
    )

    cursos_por_nivel = (
        db.session.query(Nivel.nombre, func.count(AsignacionCurso.id))
        .join(AsignacionCurso, AsignacionCurso.nivel_id == Nivel.id, isouter=True)
        .group_by(Nivel.id)
        .all()
    )

    matriculas_por_año = (
        db.session.query(Matricula.año, func.count(Matricula.id))
        .group_by(Matricula.año)
        .order_by(Matricula.año)
        .all()
    )

    return render_template(
        'dashboard/index.html',
        total_estudiantes=total_estudiantes,
        total_niveles=total_niveles,
        total_cursos=total_cursos,
        estudiantes_por_nivel=estudiantes_por_nivel,
        cursos_por_nivel=cursos_por_nivel,
        matriculas_por_año=matriculas_por_año
    )
