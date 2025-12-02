from flask import Blueprint, render_template, request, redirect, url_for
from app import db
from app.models.models import Nivel, Curso, AsignacionCurso

niveles_bp = Blueprint('niveles', __name__, url_prefix='/niveles')

# ─────────────────────────────
# LISTAR NIVELES
# ─────────────────────────────
@niveles_bp.route('/')
def index():
    niveles = Nivel.query.all()
    return render_template('niveles/index.html', niveles=niveles)

# ─────────────────────────────
# CREAR NIVEL
# ─────────────────────────────
@niveles_bp.route('/nuevo', methods=['GET', 'POST'])
def nuevo():
    if request.method == 'POST':
        nombre = request.form['nombre']
        nivel = Nivel(nombre=nombre)
        db.session.add(nivel)
        db.session.commit()
        return redirect(url_for('niveles.index'))
    return render_template('niveles/nuevo.html')

# ─────────────────────────────
# LISTAR CURSOS
# ─────────────────────────────
@niveles_bp.route('/cursos')
def cursos():
    cursos = Curso.query.all()
    niveles = Nivel.query.all()
    return render_template('niveles/cursos.html', cursos=cursos, niveles=niveles)

##ELIMINAR UNA UN NIVEL

@niveles_bp.route('/eliminar/<int:id>', methods=['POST'])
def eliminar(id):
    nivel = Nivel.query.get(id)
    if nivel:
        db.session.delete(nivel)
        db.session.commit()
    return redirect(url_for('niveles.index'))



# ─────────────────────────────
# CREAR CURSO
# ─────────────────────────────
@niveles_bp.route('/cursos/nuevo', methods=['GET', 'POST'])
def nuevo_curso():
    if request.method == 'POST':
        nombre = request.form['nombre']
        descripcion = request.form.get('descripcion', '')
        nivel_id = request.form['nivel_id']

        curso = Curso(
            nombre=nombre,
            descripcion=descripcion,
            nivel_id=nivel_id
        )

        db.session.add(curso)
        db.session.commit()
        return redirect(url_for('niveles.cursos'))

    niveles = Nivel.query.all()
    return render_template('niveles/nuevo_curso.html', niveles=niveles)


