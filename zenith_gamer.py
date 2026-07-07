from flask import Flask

app = Flask(__name__)

pagina = """
<!DOCTYPE html>
<html>

<head>
<title>🔥ZENITH GAMER🔥</title>

<style>

body {
    background: #000;
    color: white;
    text-align: center;
    font-family: Arial, sans-serif;
}

h1 {
    color: cyan;
    font-size: 50px;
    text-shadow: 0 0 20px cyan;
}

.caja {
    border: 2px solid cyan;
    padding: 20px;
    margin: 30px auto;
    width: 80%;
    border-radius: 20px;
    background: #111;
    box-shadow: 0 0 15px cyan;
}

h2 {
    color: orange;
}

.boton {
    display: inline-block;
    background: green;
    color: white;
    padding: 15px 25px;
    border-radius: 15px;
    text-decoration: none;
    margin-top: 20px;
}

</style>

</head>

<body>

<h1>🔥ZENITH GAMER🔥</h1>


<div class="caja">

<h2>🎮 Bienvenido Gamer</h2>

<p>
Tienda gamer dedicada a la venta de cuentas de Free Fire.
</p>

</div>


<div class="caja">

<h2>⚡ Información</h2>

<p>🔥 Ofrecemos cuentas de Free Fire</p>

<p>📍 Ubicación: Cárdenas, Cuba</p>

<p>💻 Estilo: Gamer y tecnológico</p>

</div>


<div class="caja">

<h2>📲 Contacto</h2>

<p>
Habla con nosotros por WhatsApp:
</p>

<p>
📱 +52 9983220128
</p>

<a class="boton" href="https://wa.me/529983220128" target="_blank">
WHATSAPP
</a>

</div>


<div class="caja">

<h2>🚀 ZENITH GAMER</h2>

<p>
🔥 Gracias por visitarnos 🔥
</p>

</div>


</body>

</html>
"""


@app.route("/")
def inicio():
    return pagina


if __name__ == "__main__":
    app.run(debug=True)