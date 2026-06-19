from flask import Flask, render_template, url_for

app = Flask(__name__)

# SIMULACIÓN REAL DE ENTRADA DESDE LA APK MÓVIL:
# Recibimos un listado de coordenadas geométricas reales (X, Y) enviadas por el hardware
coordenadas_apk = [
    {"x": 0, "y": 1},
    {"x": 1, "y": 0},
    {"x": 1, "y": 2},
    {"x": 2, "y": 1},
    {"x": 2, "y": 3},
    {"x": 3, "y": 2}
]

def generar_matriz_procesada(puntos):
    # Creamos una matriz vacía de 4x4 (llena de ceros) usando lógica pura de Python
    matriz = [[0 for _ in range(4)] for _ in range(4)]
    
    # Procesamos las coordenadas recibidas de la APK y encendemos los puntos físicos (valor 1)
    for punto in puntos:
        x = punto["x"]
        y = punto["y"]
        # Validamos que la coordenada esté dentro del rango del hardware (0 a 3)
        if 0 <= x < 4 and 0 <= y < 4:
            matriz[x][y] = 1
            
    return matriz

@app.route('/')
def index():
    # Procesamos los datos simulados en el backend antes de renderizar
    matriz_final = generar_matriz_procesada(coordenadas_apk)
    return render_template('index.html', matriz=matriz_final)

@app.route('/vista2')
def vista2():
    matriz_final = generar_matriz_procesada(coordenadas_apk)
    return render_template('vista2.html', matriz=matriz_final)

@app.route('/vista3')
def vista3():
    matriz_final = generar_matriz_procesada(coordenadas_apk)
    return render_template('vista3.html', matriz=matriz_final)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
