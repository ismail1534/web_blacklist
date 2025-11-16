from flask import Flask, render_template, request
import subprocess

app = Flask(__name__)

BLACKLIST = ["ls", "cat", "flag", "|", "&"]


@app.route("/", methods=["GET", "POST"])
def index():
    result = ""
    error = ""

    if request.method == "POST":
        ip = request.form.get("ip", "").strip()

        lowered_ip = ip.lower()
        if any(item in lowered_ip for item in BLACKLIST):
            error = "Input contains blocked keywords. Try something else."
        else:
            command = f"ping -c 3 {ip}"
            completed = subprocess.run(
                command,
                shell=True,
                capture_output=True,
                text=True,
            )
            stdout = completed.stdout or ""
            stderr = completed.stderr or ""
            result = stdout + stderr

    return render_template("index.html", result=result, error=error)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=80, debug=False)

