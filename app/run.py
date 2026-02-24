from flask import Flask, render_template, request, redirect, url_for, flash
from db import get_db

app = Flask(__name__)
app.secret_key = "biblioteca"

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/alumno", methods=["GET", "POST"])
def alumno():
    db = get_db()
    cursor = db.cursor(dictionary=True)

    # INSERTAR
    if request.method == "POST":
        cursor.execute("""
            INSERT INTO alumno (nombre, grupo, correo, celular)
            VALUES (%s, %s, %s, %s)
        """, (
            request.form["nombre"],
            request.form["grupo"],
            request.form["correo"],
            request.form["celular"]
        ))
        db.commit()
        flash("Alumno agregado", "success")
        return redirect(url_for("alumno"))

    # BUSCADOR
    q = request.args.get("q", "")
    if q:
        cursor.execute("""
            SELECT * FROM alumno
            WHERE nombre LIKE %s OR grupo LIKE %s
        """, (f"%{q}%", f"%{q}%"))
    else:
        cursor.execute("SELECT * FROM alumno")

    alumnos = cursor.fetchall()
    cursor.close()
    db.close()

    return render_template("alumno.html", alumnos=alumnos)


@app.route("/alumno/eliminar/<int:id>")
def eliminar_alumno(id):
    db = get_db()
    cursor = db.cursor()
    cursor.execute("DELETE FROM alumno WHERE id_alumno = %s", (id,))
    db.commit()
    cursor.close()
    db.close()
    flash("Alumno eliminado", "danger")
    return redirect(url_for("alumno"))

@app.route("/alumno/editar/<int:id>", methods=["GET", "POST"])
def editar_alumno(id):
    db = get_db()
    cursor = db.cursor(dictionary=True)

    if request.method == "POST":
        cursor.execute("""
            UPDATE alumno
            SET nombre=%s, grupo=%s, correo=%s, celular=%s
            WHERE id_alumno=%s
        """, (
            request.form["nombre"],
            request.form["grupo"],
            request.form["correo"],
            request.form["celular"],
            id
        ))
        db.commit()
        flash("Alumno actualizado correctamente ✏️", "warning")
        return redirect(url_for("alumno"))

    cursor.execute("SELECT * FROM alumno WHERE id_alumno = %s", (id,))
    alumno = cursor.fetchone()
    cursor.close()
    db.close()

    return render_template("editar_alumno.html", alumno=alumno)

@app.route("/bibliotecario", methods=["GET", "POST"])
def bibliotecario():
    db = get_db()
    cursor = db.cursor(dictionary=True)

    if request.method == "POST":
        cursor.execute("""
            INSERT INTO bibliotecario (nombre, turno, usuario, correo)
            VALUES (%s, %s, %s, %s)
        """, (
            request.form["nombre"],
            request.form["turno"],
            request.form["usuario"],
            request.form["correo"]
        ))
        db.commit()
        flash("Bibliotecario agregado", "success")
        return redirect(url_for("bibliotecario"))

    q = request.args.get("q", "")
    if q:
        cursor.execute("""
            SELECT * FROM bibliotecario
            WHERE nombre LIKE %s OR turno LIKE %s
        """, (f"%{q}%", f"%{q}%"))
    else:
        cursor.execute("SELECT * FROM bibliotecario")

    bibliotecarios = cursor.fetchall()
    cursor.close()
    db.close()

    return render_template("bibliotecario.html", bibliotecarios=bibliotecarios)

@app.route("/bibliotecario/eliminar/<int:id>")
def eliminar_bibliotecario(id):
    db = get_db()
    cursor = db.cursor()
    cursor.execute("DELETE FROM bibliotecario WHERE id_bibliotecario = %s", (id,))
    db.commit()
    cursor.close()
    db.close()
    flash("Bibliotecario eliminado", "danger")
    return redirect(url_for("bibliotecario"))

@app.route("/bibliotecario/editar/<int:id>", methods=["GET", "POST"])
def editar_bibliotecario(id):
    db = get_db()
    cursor = db.cursor(dictionary=True)

    if request.method == "POST":
        cursor.execute("""
            UPDATE bibliotecario
            SET nombre=%s, turno=%s, usuario=%s, correo=%s
            WHERE id_bibliotecario=%s
        """, (
            request.form["nombre"],
            request.form["turno"],
            request.form["usuario"],
            request.form["correo"],
            id
        ))
        db.commit()
        flash("Bibliotecario actualizado", "warning")
        return redirect(url_for("bibliotecario"))

    cursor.execute("SELECT * FROM bibliotecario WHERE id_bibliotecario=%s", (id,))
    bibliotecario = cursor.fetchone()
    cursor.close()
    db.close()

    return render_template("editar_bibliotecario.html", bibliotecario=bibliotecario)

@app.route("/libro", methods=["GET", "POST"])
def libro():
    db = get_db()
    cursor = db.cursor(dictionary=True)

    if request.method == "POST":
        cursor.execute("""
            INSERT INTO libro (ISBN, titulo, autor, editorial, anio_pub)
            VALUES (%s, %s, %s, %s, %s)
        """, (
            request.form["isbn"],
            request.form["titulo"],
            request.form["autor"],
            request.form["editorial"],
            request.form["anio_pub"]
        ))
        db.commit()
        flash("Libro registrado", "success")
        return redirect(url_for("libro"))

    q = request.args.get("q", "")
    if q:
        cursor.execute("""
            SELECT * FROM libro
            WHERE ISBN LIKE %s OR titulo LIKE %s
        """, (f"%{q}%", f"%{q}%"))
    else:
        cursor.execute("SELECT * FROM libro")

    libros = cursor.fetchall()
    cursor.close()
    db.close()

    return render_template("libro.html", libros=libros)


@app.route("/libro/eliminar/<isbn>")
def eliminar_libro(isbn):
    db = get_db()
    cursor = db.cursor()
    cursor.execute("DELETE FROM libro WHERE ISBN = %s", (isbn,))
    db.commit()
    cursor.close()
    db.close()
    flash("Libro eliminado", "danger")
    return redirect(url_for("libro"))

@app.route("/libro/editar/<isbn>", methods=["GET", "POST"])
def editar_libro(isbn):
    db = get_db()
    cursor = db.cursor(dictionary=True)

    if request.method == "POST":
        cursor.execute("""
            UPDATE libro
            SET titulo=%s, autor=%s, editorial=%s, anio_pub=%s
            WHERE ISBN=%s
        """, (
            request.form["titulo"],
            request.form["autor"],
            request.form["editorial"],
            request.form["anio_pub"],
            isbn
        ))
        db.commit()
        flash("Libro actualizado", "warning")
        return redirect(url_for("libro"))

    cursor.execute("SELECT * FROM libro WHERE ISBN=%s", (isbn,))
    libro = cursor.fetchone()
    cursor.close()
    db.close()

    return render_template("editar_libro.html", libro=libro)

@app.route("/prestamo", methods=["GET", "POST"])
def prestamo():
    db = get_db()
    cursor = db.cursor(dictionary=True)

    if request.method == "POST":
        cursor.execute("""
            INSERT INTO prestamo
            (ISBN, id_bibliotecario, id_alumno, fecha_prestamo, fecha_devolucion)
            VALUES (%s, %s, %s, %s, %s)
        """, (
            request.form["isbn"],
            request.form["id_bibliotecario"],
            request.form["id_alumno"],
            request.form["fecha_prestamo"],
            request.form["fecha_devolucion"]
        ))
        db.commit()
        flash("Préstamo registrado", "success")
        return redirect(url_for("prestamo"))

    q = request.args.get("q", "")
    sql = """
        SELECT p.id_prestamo, l.titulo, a.nombre AS alumno,
               b.nombre AS bibliotecario,
               p.fecha_prestamo, p.fecha_devolucion
        FROM prestamo p
        JOIN libro l ON p.ISBN = l.ISBN
        JOIN alumno a ON p.id_alumno = a.id_alumno
        JOIN bibliotecario b ON p.id_bibliotecario = b.id_bibliotecario
    """

    if q:
        sql += " WHERE l.titulo LIKE %s OR a.nombre LIKE %s"
        cursor.execute(sql, (f"%{q}%", f"%{q}%"))
    else:
        cursor.execute(sql)

    prestamos = cursor.fetchall()
    cursor.close()
    db.close()

    return render_template("prestamo.html", prestamos=prestamos)

@app.route("/prestamo/eliminar/<int:id>")
def eliminar_prestamo(id):
    db = get_db()
    cursor = db.cursor()
    cursor.execute("DELETE FROM prestamo WHERE id_prestamo = %s", (id,))
    db.commit()
    cursor.close()
    db.close()
    flash("Préstamo eliminado", "danger")
    return redirect(url_for("prestamo"))

@app.route("/prestamo/editar/<int:id>", methods=["GET", "POST"])
def editar_prestamo(id):
    db = get_db()
    cursor = db.cursor(dictionary=True)

    if request.method == "POST":
        cursor.execute("""
            UPDATE prestamo
            SET ISBN=%s, id_alumno=%s, id_bibliotecario=%s,
                fecha_prestamo=%s, fecha_devolucion=%s
            WHERE id_prestamo=%s
        """, (
            request.form["isbn"],
            request.form["id_alumno"],
            request.form["id_bibliotecario"],
            request.form["fecha_prestamo"],
            request.form["fecha_devolucion"],
            id
        ))
        db.commit()
        flash("Préstamo actualizado", "warning")
        return redirect(url_for("prestamo"))

    cursor.execute("SELECT * FROM prestamo WHERE id_prestamo=%s", (id,))
    prestamo = cursor.fetchone()
    cursor.close()
    db.close()

    return render_template("editar_prestamo.html", prestamo=prestamo)

if __name__ == "__main__":
    app.run(debug=True)