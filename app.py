from flask import Flask
from controllers.CursoController import CursoController

app = Flask(__name__)
app.config['JSON_AS_ASCII'] = False

# Listar todos los cursos
@app.route('/')
def index():
    return CursoController.index()

# Ver el formulario de registro
@app.route('/cursos/crear')
def create():
    return CursoController.create()

# Procesar el guardado del formulario de registro
@app.route('/cursos/guardar', methods=['POST'])
def store():
    return CursoController.store()

# Ver el formulario de edición cargando un ID específico
@app.route('/cursos/editar/<int:id>')
def edit(id):
    return CursoController.edit(id)

# Procesar la actualización del formulario de edición
@app.route('/cursos/actualizar/<int:id>', methods=['POST'])
def update(id):
    return CursoController.update(id)

# Ruta para eliminar un registro
@app.route('/cursos/eliminar/<int:id>')
def destroy(id):
    return CursoController.destroy(id)

if __name__ == '__main__':
    app.run(debug=True, port=5000)