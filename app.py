from flask import Flask, render_template, request
import numpy as np

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    resultado = None

    if request.method == "POST":
        try:
            a = float(request.form["a"])
            b = float(request.form["b"])
            h = float(request.form["h"])
            p = float(request.form["p"])
            e = float(request.form["e"])
            v = float(request.form["v"])
        except:
            return "Erro nos dados. Preencha corretamente!"

        x = a / 2
        y = b / 2

        D = (e * (h**3)) / (12 * (1 - (v**2)))
        N = 15

        w = 0
        Mx = 0
        My = 0
        Mxy = 0

        for m in range(1, N+1, 2):
            for n in range(1, N+1, 2):

                termo = ((m/a)**2 + (n/b)**2)

                seno = np.sin(m * np.pi * x / a) * np.sin(n * np.pi * y / b)
                cosseno = np.cos(m * np.pi * x / a) * np.cos(n * np.pi * y / b)

                w += (16 * p) / (D * np.pi**6) * (
                    seno / (m * n * termo**2)
                )

                Mx += (16 * p) / (np.pi**4) * (
                    ((m/a)**2 + v * (n/b)**2) /
                    (m * n * termo**2)
                ) * seno

                My += (16 * p) / (np.pi**4) * (
                    (v * (m/a)**2 + (n/b)**2) /
                    (m * n * termo**2)
                ) * seno

                Mxy += -(16 * (1 - v) * p) / (np.pi**4 * a * b) * (
                    cosseno / (termo**2)
                )

        resultado = {
            "w": f"{w:.6e}",
            "Mx": f"{Mx:.2f}",
            "My": f"{My:.2f}",
            "Mxy": f"{Mxy:.2f}"
        }

    return render_template("index.html", resultado=resultado)


if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)