# Laboratorio S08
from flask import Flask
 
app = Flask(__name__)
 
@app.route('/')
def inicio():
    return '<h1>Mi primera aplicación con Flask</h1><p>Laboratorio S07b - Programación IV</p>'
 
@app.route('/acerca')
def acerca():
     return '<h1>Acerca del estudiante</h1>' \
     '<p>Nombre: Daniel Arias Fernandez.</p>' \
        '<p>Esperamos hacer una web interactiva con bases de datos.</p>'

@app.route ('/Contacto')
def contacto():
 return '<h1>Enviar solicitud al correo: </h1>' \
        '<h2><p>Intitucion@upoli.cr</p></h2>' 

 
if __name__ == '__main__':
 
 app.run(debug=True)