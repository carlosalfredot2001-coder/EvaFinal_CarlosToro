
from flask import Flask, render_template, request

app = Flask(__name__)



@app.route('/')
def inicio():
    return render_template('index.html')



@app.route('/ejercicio1')
def ejercicio1():
    return render_template('ejercicio1.html')



@app.route('/calcular_compra', methods=['POST'])
def calcular_compra():

    nombre = request.form['nombre']
    edad = int(request.form['edad'])
    cantidad = int(request.form['cantidad'])

    precio_tarros = 9000

    total_sin_descuento = cantidad * precio_tarros


    if edad >= 18 and edad <= 30:
        porcentaje = 0.15

    elif edad > 30:
        porcentaje = 0.25

    else:
        porcentaje = 0

    descuento = total_sin_descuento * porcentaje

    total_pagar = total_sin_descuento - descuento

    return render_template(
        'resultado.html',
        nombre=nombre,
        total_sin_descuento=total_sin_descuento,
        descuento=descuento,
        total_pagar=total_pagar
    )



@app.route('/ejercicio2')
def ejercicio2():
    return render_template('ejercicio2.html', mensaje='')




@app.route('/verificar_usuario', methods=['POST'])
def verificar_usuario():

    usuario = request.form['usuario']
    password = request.form['password']

    if usuario == 'juan' and password == 'admin':

        mensaje = 'Bienvenido administrador juan'

    elif usuario == 'pepe' and password == 'user':

        mensaje = 'Bienvenido usuario pepe'

    else:

        mensaje = 'Usuario o contraseña incorrectos'

    return render_template(
        'ejercicio2.html',
        mensaje=mensaje
    )




if __name__ == '__main__':
    app.run(debug=True)
