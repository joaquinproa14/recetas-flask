from flask import Flask
app = Flask(__name__)

@app.route('/recetas')
def recetas():
    html = """
    <h1>Mis Recetas</h1>
    <h2>Pizza Casera</h2>
    <p>Masa crocante con salsa de tomate y queso.</p>
    <img src="https://upload.wikimedia.org/wikipedia/commons/6/64/Pizza_1.jpg" width="300">

    <h2>Ensalada César</h2>
    <p>Fresca con lechuga, crutones y aderezo especial.</p>
    <img src="https://upload.wikimedia.org/wikipedia/commons/9/94/Caesar_salad_%282%29.jpg" width="300">
    """
    return html

if __name__ == '__main__':
    app.run(debug=True)
