from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def inicio():
    productos = [
        {"nombre": "Leche entera", "precio": 28, "categoria": "Lácteos"},
        {"nombre": "Queso Oaxaca", "precio": 145, "categoria": "Quesos"},
        {"nombre": "Crema natural", "precio": 35, "categoria": "Lácteos"},
        {"nombre": "Jamón de pavo", "precio": 95, "categoria": "Carnes frías"},
        {"nombre": "Yogurt natural", "precio": 32, "categoria": "Lácteos"},
        {"nombre": "Queso panela", "precio": 110, "categoria": "Quesos"},
        {"nombre": "Mantequilla", "precio": 48, "categoria": "Lácteos"},
        {"nombre": "Queso manchego", "precio": 135, "categoria": "Quesos"}
    ]

    return render_template("index.html", productos=productos)


if __name__ == "__main__":
    app.run(debug=True)