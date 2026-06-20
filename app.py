from flask import Flask, render_template, request, session, send_file
import os
from core.erlang import erlang_b
from core.overflow import hitung_overflow
from core.konversi import y_to_a
from core.pratt import hitung_pratt
from core.moe import hitung_moe
from core.chart import generate_erlang_chart
from core.pdf_export import export_pdf
from core.excel_export import export_excel


app = Flask(__name__)
app.secret_key = "traffic_engineering_suite"

@app.route("/")
def dashboard():
    return render_template("dashboard.html")


@app.route("/erlang", methods=["GET", "POST"])
def erlang():

    result = None

    if request.method == "POST":

        A = float(request.form["traffic"])
        N = int(request.form["channel"])

        result = erlang_b(A, N)

        session["traffic"] = A
        session["channel"] = N
        session["blocking"] = result

    return render_template(
        "erlang.html",
        result=result
    )


@app.route("/overflow", methods=["GET", "POST"])
def overflow():

    result = None

    if request.method == "POST":

        A = float(request.form["traffic"])
        N = int(request.form["channel"])

        result = hitung_overflow(A, N)

    return render_template(
        "overflow.html",
        result=result
    )


@app.route("/konversi", methods=["GET", "POST"])
def konversi():

    result = None

    if request.method == "POST":

        Y = float(request.form["y"])
        B = float(request.form["b"])

        result = y_to_a(Y, B)

    return render_template(
        "konversi.html",
        result=result
    )


@app.route("/pratt", methods=["GET", "POST"])
def pratt():

    result = None

    if request.method == "POST":

        A = float(request.form["traffic"])
        C1 = float(request.form["c1"])
        C2 = float(request.form["c2"])
        C3 = float(request.form["c3"])
        Halt = float(request.form["halt"])

        result = hitung_pratt(
            A,
            C1,
            C2,
            C3,
            Halt
        )

    return render_template(
        "pratt.html",
        result=result
    )


@app.route("/moe", methods=["GET", "POST"])
def moe():

    result = None

    if request.method == "POST":

        A = float(request.form["traffic"])
        cost = float(request.form["cost"])
        revenue = float(request.form["revenue"])

        result = hitung_moe(
            A,
            cost,
            revenue
        )

    return render_template(
        "moe.html",
        result=result
    )


@app.route("/chart")
def chart():

    A = session.get("traffic")

    if A is None:
        return """
        <h3>Belum ada data trafik.</h3>
        <p>Silakan hitung Erlang B terlebih dahulu.</p>
        """

    generate_erlang_chart(A)

    return render_template(
        "chart.html",
        traffic=A
    )


@app.route("/export-pdf")
def export_pdf_route():

    if "traffic" not in session or "channel" not in session or "blocking" not in session:
        return "Silakan hitung Erlang terlebih dahulu sebelum export PDF."

    os.makedirs("exports", exist_ok=True)

    filename = "exports/hasil.pdf"

    export_pdf(
        filename,
        "Traffic Engineering Report",
        [
            f"Traffic (A): {session.get('traffic')}",
            f"Channel (N): {session.get('channel')}",
            f"Blocking Probability: {session.get('blocking')}"
        ]
    )

    return send_file(filename, as_attachment=True)

@app.route("/export-excel")
def export_excel_route():

    if "traffic" not in session or "channel" not in session or "blocking" not in session:
        return "Silakan hitung Erlang terlebih dahulu sebelum export Excel."

    os.makedirs("exports", exist_ok=True)

    filename = "exports/hasil.xlsx"

    data = [
        ["Parameter", "Nilai"],
        ["Traffic (A)", session.get("traffic")],
        ["Channel (N)", session.get("channel")],
        ["Blocking Probability", session.get("blocking")]
    ]

    export_excel(filename, data)

    return send_file(filename, as_attachment=True)

@app.route("/about")
def about():
    return render_template("about.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)