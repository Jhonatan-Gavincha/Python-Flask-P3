from flask import render_template, request, redirect
from models.CursoModel import CursoModel

class CursoController:
    @staticmethod
    def index():
        lista_cursos = CursoModel.get_all()
        return render_template('index.html', cursos=lista_cursos)

    @staticmethod
    def create():
        return render_template('create.html')

    @staticmethod
    def store():
        nombre_curso = request.form['nombre_curso']
        instructor = request.form['instructor']
        creditos = request.form['creditos']
        cupo_maximo = request.form['cupo_maximo']
        
        CursoModel.create(nombre_curso, instructor, creditos, cupo_maximo)
        return redirect('/')

    @staticmethod
    def edit(id):
        curso_seleccionado = CursoModel.get_by_id(id)
        if curso_seleccionado:
            return render_template('edit.html', curso=curso_seleccionado)
        return "Curso no encontrado", 404

    @staticmethod
    def update(id):
        nombre_curso = request.form['nombre_curso']
        instructor = request.form['instructor']
        creditos = request.form['creditos']
        cupo_maximo = request.form['cupo_maximo']
        
        CursoModel.update(id, nombre_curso, instructor, creditos, cupo_maximo)
        return redirect('/')

    @staticmethod
    def destroy(id):
        CursoModel.delete(id)
        return redirect('/')