from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def inicio():
    return render_template('index.html')

'''
valor tarro de pintura $9000
Descuento 1  0% ==0 and <= 18
Descuento 2  15%  >= 18 and <= 30
Descuento 3  30%  >= 30
'''

@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    if request.method == 'POST':
        nombre = str(request.form['nombre'])
        edad = float(request.form['edad'])
        cantidad = float(request.form['cantidad'])

        valor_sindescuento = cantidad * 9000
        promo = 0

        if 0 <= edad < 18:
            promo = 0
        elif 18 <= edad <= 30:
            promo = valor_sindescuento * 0.15
        elif edad > 30:
            promo = valor_sindescuento * 0.30

        valor_total = valor_sindescuento - promo

        
        return render_template(
            'ejercicio1.html',
            nombre=nombre,
            edad=edad,
            cantidad=cantidad,
            promo=promo,
            valor_total=valor_total,
            valor_sindescuento=round(valor_sindescuento, 1)
        )

    return render_template('ejercicio1.html')


@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    usuario = None
    clave = None
    mensaje = None

    if request.method == 'POST':
        usuario = str(request.form.get('usuario', ''))
        clave = str(request.form.get('clave', ''))
        

        if usuario == "jorge" and clave == "examen":
         
            mensaje = "Bienvenido Jorge"  
        elif usuario == "alumno" and clave != "examen":
            mensaje = "Contraseña incorrecta"
        else:
            mensaje = "Usuario incorrecto"

        return render_template(
            'ejercicio2.html',
            usuario=usuario,
            clave=clave,
            mensaje=mensaje
        )
    
    return render_template('ejercicio2.html')

if __name__ == '__main__':
    app.run(debug=True)

