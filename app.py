from flask import Flask, render_template, request
from engine.inference_engine import run_inference

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/konsultasi")
def konsultasi():
    return render_template("konsultasi.html")

@app.route("/diagnosa", methods=["POST"])
def diagnosa():
    gejala_dipilih = request.form.getlist("gejala")

    if not gejala_dipilih:
        return render_template(
            "konsultasi.html",
            error="Silakan pilih minimal satu gejala!"
        )

    # Jalankan mesin inferensi Forward Chaining
    result = run_inference(gejala_dipilih)

    return render_template(
        "hasil.html",
        result=result,
        gejala=gejala_dipilih
    )

if __name__ == "__main__":
    app.run(debug=True)