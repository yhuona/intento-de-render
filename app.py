from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def crear_base_datos():
    conexion = sqlite3.connect("deportes.db")
    cursor = conexion.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS deportes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            categoria TEXT NOT NULL,
            jugadores TEXT NOT NULL,
            rangos TEXT NOT NULL,
            entrenamiento TEXT NOT NULL,
            duracion TEXT NOT NULL,
            beneficios TEXT NOT NULL
        )
    """)
    conexion.commit()
    conexion.close()

@app.route("/")
def inicio():
    conexion = sqlite3.connect("deportes.db")
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM deportes")
    deportes = cursor.fetchall()
    conexion.close()

    return render_template("lists.html", deportes=deportes)

@app.route("/agregar", methods=["POST"])
def agregar():
    nombre = request.form["nombre"] 
    categoria = request.form["categoria"]
    jugadores = request.form["jugadores"]   
    rangos = request.form["rangos"]
    entrenamiento = request.form["entrenamiento"]
    duracion = request.form["duracion"]
    beneficios = request.form["beneficios"]

    conexion = sqlite3.connect("deportes.db")
    cursor = conexion.cursor()
    
    cursor.execute("""
        INSERT INTO deportes 
        (nombre, categoria, jugadores, rangos, entrenamiento, duracion, beneficios) 
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (nombre, categoria, jugadores, rangos, entrenamiento, duracion, beneficios))
    
    conexion.commit()
    conexion.close()
    return redirect("/")

@app.route('/horarios')
def horarios():
    return render_template('horarios.html')

@app.route('/galeria')
def galeria():
    return render_template('galeria.html')

    crear_base_datos()

if __name__ == "__main__":
    app.run(debug=True)