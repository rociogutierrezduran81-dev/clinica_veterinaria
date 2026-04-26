from flask import Flask, render_template, request, redirect, url_for
import pymysql

app = Flask(__name__)

# Conexión a la base de datos
def get_db():
    return pymysql.connect(
        host='172.20.10.2',
        user='web_user',
        password='WebPass123!',
        database='clinica_veterinaria',
        cursorclass=pymysql.cursors.DictCursor
    )

# ─── PÁGINA PRINCIPAL ───────────────────────────────────────────────
@app.route('/')
def index():
    return render_template('index.html')

# ─── PROPIETARIOS ───────────────────────────────────────────────────
@app.route('/propietarios')
def propietarios():
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM propietarios")
    datos = cursor.fetchall()
    db.close()
    return render_template('propietarios.html', propietarios=datos)

@app.route('/propietarios/nuevo', methods=['GET', 'POST'])
def nuevo_propietario():
    if request.method == 'POST':
        nombre = request.form['nombre']
        telefono = request.form['telefono']
        email = request.form['email']
        db = get_db()
        cursor = db.cursor()
        cursor.execute("INSERT INTO propietarios (nombre, telefono, email) VALUES (%s, %s, %s)",
                      (nombre, telefono, email))
        db.commit()
        db.close()
        return redirect(url_for('propietarios'))
    return render_template('nuevo_propietario.html')

@app.route('/propietarios/editar/<int:id>', methods=['GET', 'POST'])
def editar_propietario(id):
    db = get_db()
    cursor = db.cursor()
    if request.method == 'POST':
        nombre = request.form['nombre']
        telefono = request.form['telefono']
        email = request.form['email']
        cursor.execute("UPDATE propietarios SET nombre=%s, telefono=%s, email=%s WHERE id=%s",
                      (nombre, telefono, email, id))
        db.commit()
        db.close()
        return redirect(url_for('propietarios'))
    cursor.execute("SELECT * FROM propietarios WHERE id=%s", (id,))
    propietario = cursor.fetchone()
    db.close()
    return render_template('editar_propietario.html', propietario=propietario)

@app.route('/propietarios/eliminar/<int:id>')
def eliminar_propietario(id):
    db = get_db()
    cursor = db.cursor()
    cursor.execute("DELETE FROM propietarios WHERE id=%s", (id,))
    db.commit()
    db.close()
    return redirect(url_for('propietarios'))

# ─── MASCOTAS ───────────────────────────────────────────────────────
@app.route('/mascotas')
def mascotas():
    db = get_db()
    cursor = db.cursor()
    cursor.execute("""
        SELECT m.*, p.nombre as nombre_propietario 
        FROM mascotas m 
        JOIN propietarios p ON m.propietario_id = p.id
    """)
    datos = cursor.fetchall()
    db.close()
    return render_template('mascotas.html', mascotas=datos)

@app.route('/mascotas/nuevo', methods=['GET', 'POST'])
def nueva_mascota():
    db = get_db()
    cursor = db.cursor()
    if request.method == 'POST':
        nombre = request.form['nombre']
        especie = request.form['especie']
        raza = request.form['raza']
        fecha_nac = request.form['fecha_nac']
        propietario_id = request.form['propietario_id']
        cursor.execute("INSERT INTO mascotas (nombre, especie, raza, fecha_nac, propietario_id) VALUES (%s, %s, %s, %s, %s)",
                      (nombre, especie, raza, fecha_nac, propietario_id))
        db.commit()
        db.close()
        return redirect(url_for('mascotas'))
    cursor.execute("SELECT * FROM propietarios")
    propietarios = cursor.fetchall()
    db.close()
    return render_template('nueva_mascota.html', propietarios=propietarios)

@app.route('/mascotas/eliminar/<int:id>')
def eliminar_mascota(id):
    db = get_db()
    cursor = db.cursor()
    cursor.execute("DELETE FROM mascotas WHERE id=%s", (id,))
    db.commit()
    db.close()
    return redirect(url_for('mascotas'))

# ─── BÚSQUEDA ───────────────────────────────────────────────────────
@app.route('/buscar')
def buscar():
    especie = request.args.get('especie', '')
    raza = request.args.get('raza', '')
    propietario = request.args.get('propietario', '')
    db = get_db()
    cursor = db.cursor()
    query = """
        SELECT m.*, p.nombre as nombre_propietario
        FROM mascotas m
        JOIN propietarios p ON m.propietario_id = p.id
        WHERE m.especie LIKE %s
        AND m.raza LIKE %s
        AND p.nombre LIKE %s
    """
    cursor.execute(query, (
        '%' + especie + '%',
        '%' + raza + '%',
        '%' + propietario + '%'
    ))
    resultados = cursor.fetchall()
    db.close()
    return render_template('buscar.html', resultados=resultados, especie=especie, raza=raza, propietario=propietario)
# ─── CITAS ───────────────────────────────────────────────────────────
@app.route('/citas')
def citas():
    db = get_db()
    cursor = db.cursor()
    cursor.execute("""
        SELECT c.*, m.nombre as nombre_mascota, v.nombre as nombre_veterinario
        FROM citas c
        JOIN mascotas m ON c.mascota_id = m.id
        JOIN veterinarios v ON c.veterinario_id = v.id
    """)
    datos = cursor.fetchall()
    db.close()
    return render_template('citas.html', citas=datos)

@app.route('/citas/nuevo', methods=['GET', 'POST'])
def nueva_cita():
    db = get_db()
    cursor = db.cursor()
    if request.method == 'POST':
        mascota_id = request.form['mascota_id']
        veterinario_id = request.form['veterinario_id']
        fecha_hora = request.form['fecha_hora']
        motivo = request.form['motivo']
        estado = request.form['estado']
        cursor.execute("INSERT INTO citas (mascota_id, veterinario_id, fecha_hora, motivo, estado) VALUES (%s, %s, %s, %s, %s)",
                      (mascota_id, veterinario_id, fecha_hora, motivo, estado))
        db.commit()
        db.close()
        return redirect(url_for('citas'))
    cursor.execute("SELECT * FROM mascotas")
    mascotas = cursor.fetchall()
    cursor.execute("SELECT * FROM veterinarios")
    veterinarios = cursor.fetchall()
    db.close()
    return render_template('nueva_cita.html', mascotas=mascotas, veterinarios=veterinarios)

@app.route('/citas/eliminar/<int:id>')
def eliminar_cita(id):
    db = get_db()
    cursor = db.cursor()
    cursor.execute("DELETE FROM citas WHERE id=%s", (id,))
    db.commit()
    db.close()
    return redirect(url_for('citas'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
