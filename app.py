from flask import Flask, render_template, request, send_file, jsonify
import os
from pdf_report import make_pdf
from weather_api import get_weather_data, get_weather_summary

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/fetch", methods=["POST"])
def fetch():
    query = request.form["query"].strip()  # city or pincode
    report = get_weather_data(query)

    # Create PDF
    filename = f"{query.lower().replace(' ', '_')}.pdf"
    pdf_path = make_pdf(report, filename)

    return render_template("report.html", report=report, filename=filename)

@app.route("/api/weather/<location>")
def api_weather(location):
    """API endpoint for weather data"""
    report = get_weather_data(location)
    return jsonify(report)


@app.route("/download/<filename>")
def download(filename):
    return send_file(f"static/reports/{filename}", as_attachment=True)

if __name__ == "__main__":
    port = int(os.environ.get('PORT', 5001))
    app.run(debug=False, host='0.0.0.0', port=port)
