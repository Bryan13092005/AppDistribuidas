from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

conexion = mysql.connector.connect(
    host="mysql_secundaria",
    user="root",
    password="root",
    database="replica"
)

@app.route("/")
def index():
    cursor = conexion.cursor(dictionary=True)
    cursor.execute("SELECT * FROM peliculas")
    peliculas = cursor.fetchall()
    return render_template("index.html", peliculas=peliculas)

@app.route("/agregar", methods=["POST"])
def agregar():
    titulo = request.form["titulo"]
    genero = request.form["genero"]
    director= request.form["director"]
    anio = request.form["anio"]

    cursor = conexion.cursor()
    cursor.execute(
        "INSERT INTO peliculas (titulo, genero, director, anio) VALUES (%s, %s, %s, %s)",
        (titulo, genero, director, anio)
    )
    conexion.commit() # Guarda permanentemente los cambios realizados en la base de datos.

    return redirect("/") #envía al navegador nuevamente a la ruta principal

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)