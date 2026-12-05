
from flask import Flask, render_template, request

from engine.inference_engine import (
    run_inference,
    get_confirmation_questions,
    SYMPTOM_NAMES
)

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/konsultasi")
def konsultasi():
    return render_template("konsultasi.html")


# LANGKAH 1: Menerima gejala yang dipilih
@app.route("/diagnosa", methods=["POST"])
def diagnosa():

    gejala_dipilih = request.form.getlist("gejala")

    if not gejala_dipilih:
        return render_template(
            "konsultasi.html",
            error="Silakan pilih minimal satu gejala."
        )

    pertanyaan = get_confirmation_questions(gejala_dipilih)

    return render_template(
        "konfirmasi.html",
        gejala_dipilih=gejala_dipilih,
        pertanyaan=pertanyaan,
        nama_gejala=SYMPTOM_NAMES
    )


# LANGKAH 2: Memproses jawaban konfirmasi
@app.route("/proses_konfirmasi", methods=["POST"])
def proses_konfirmasi():

    gejala_dipilih = request.form.getlist("gejala")

    semua_pertanyaan = get_confirmation_questions(gejala_dipilih)

    jawaban_konfirmasi = {}

    for kode in gejala_dipilih:

        daftar_pertanyaan = semua_pertanyaan.get(kode, [])

        jawaban_konfirmasi[kode] = []

        for index in range(len(daftar_pertanyaan)):

            jawaban = request.form.get(
                f"jawaban_{kode}_{index}",
                "tidak_tahu"
            )

            jawaban_konfirmasi[kode].append(jawaban)

    hasil = run_inference(
        gejala_dipilih,
        jawaban_konfirmasi
    )

    return render_template(
        "hasil.html",
        result=hasil,
        gejala=gejala_dipilih,
        gejala_dipilih=gejala_dipilih
    )


if __name__ == "__main__":
    app.run(debug=True)
