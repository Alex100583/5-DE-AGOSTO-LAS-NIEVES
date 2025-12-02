from app import db
from datetime import date

from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin

class Usuario(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    usuario = db.Column(db.String(50), unique=True, nullable=False)
    contraseña_hash = db.Column(db.String(200), nullable=False)
    rol = db.Column(db.String(20), default="admin")  # admin / secretario / docente

    def set_password(self, password):
        self.contraseña_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.contraseña_hash, password)






class Nivel(db.Model):
    __tablename__ = 'niveles'
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(50), nullable=False, unique=True)
    cursos = db.relationship('Curso', secondary='asignacion_cursos', backref='niveles', lazy='dynamic')
    matriculas = db.relationship('Matricula', backref='nivel', lazy=True)

class Curso(db.Model):
    __tablename__ = 'cursos'
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    descripcion = db.Column(db.String(200))

class AsignacionCurso(db.Model):
    __tablename__ = 'asignacion_cursos'
    id = db.Column(db.Integer, primary_key=True)
    nivel_id = db.Column(db.Integer, db.ForeignKey('niveles.id'))
    curso_id = db.Column(db.Integer, db.ForeignKey('cursos.id'))

class Estudiante(db.Model):
    __tablename__ = 'estudiantes'
    id = db.Column(db.Integer, primary_key=True)
    nombres = db.Column(db.String(100), nullable=False)
    apellidos = db.Column(db.String(100), nullable=False)
    cedula = db.Column(db.String(20), unique=True, nullable=False)
    fecha_nacimiento = db.Column(db.Date, nullable=False)
    direccion = db.Column(db.String(200))
    telefono = db.Column(db.String(20))
    estado = db.Column(db.String(10), default='activo')
    matriculas = db.relationship('Matricula', backref='estudiante', lazy=True)

class Matricula(db.Model):
    __tablename__ = 'matriculas'
    id = db.Column(db.Integer, primary_key=True)
    estudiante_id = db.Column(db.Integer, db.ForeignKey('estudiantes.id'))
    nivel_id = db.Column(db.Integer, db.ForeignKey('niveles.id'))
    año = db.Column(db.String(20))
    fecha = db.Column(db.Date, default=date.today)
    cursos_asignados = db.relationship('EstudianteMatricula', backref='matricula', lazy=True)

class EstudianteMatricula(db.Model):
    __tablename__ = 'estudiantes_matricula'
    id = db.Column(db.Integer, primary_key=True)
    matricula_id = db.Column(db.Integer, db.ForeignKey('matriculas.id'))
    curso_id = db.Column(db.Integer, db.ForeignKey('cursos.id'))
