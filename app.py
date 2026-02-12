from flask import Flask, request, send_file

import subprocess
import zipfile
import os
import sys

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        singer = request.form["singer"]
        videos = request.form["videos"]
        duration = request.form["duration"]

        output_file = "result.mp3"

        subprocess.run([
            sys.executable,
            "102303077.py",
            singer,
            videos,
            duration,
            output_file
        ])

        if not os.path.exists(output_file):
            return "<h2>Error generating mashup.</h2>"

        # zip file
        with zipfile.ZipFile("mashup.zip", "w") as zipf:
            zipf.write(output_file)

        # result page
        return """
        <html>
        <head>
            <title>Mashup Ready</title>
            <style>
                body {
                    font-family: Arial;
                    background: #0f172a;
                    color: white;
                    text-align: center;
                    padding: 40px;
                }
                .card {
                    background: #1e293b;
                    padding: 30px;
                    border-radius: 15px;
                    width: 500px;
                    margin: auto;
                }
                button, a {
                    background: #38bdf8;
                    color: black;
                    padding: 12px 20px;
                    border-radius: 8px;
                    text-decoration: none;
                    font-weight: bold;
                    margin-top: 10px;
                    display: inline-block;
                }
                audio {
                    margin-top: 20px;
                    width: 100%;
                }
            </style>
        </head>

        <body>
            <div class="card">
                <h2>🎵 Mashup Created Successfully!</h2>

                <audio controls>
                    <source src="/play" type="audio/mpeg">
                </audio>

                <br><br>

                <a href="/download">Download ZIP</a>

                <br><br>

                <a href="/">Create Another Mashup</a>
            </div>
        </body>
        </html>
        """

    # homepage UI
    return """
    <html>
    <head>
        <title>Mashup Generator</title>
        <style>
            body {
                font-family: Arial;
                background: #020617;
                color: white;
                text-align: center;
                padding: 40px;
            }
            .card {
                background: #1e293b;
                padding: 30px;
                border-radius: 15px;
                width: 450px;
                margin: auto;
            }
            input {
                width: 90%;
                padding: 10px;
                margin: 10px 0;
                border-radius: 8px;
                border: none;
            }
            button {
                background: #22c55e;
                color: white;
                padding: 12px;
                width: 100%;
                border-radius: 8px;
                font-size: 16px;
                cursor: pointer;
            }
        </style>
    </head>

    <body>
        <div class="card">
            <h1>🎧 Mashup Generator</h1>

            <form method="POST">
                <input name="singer" placeholder="Singer name" required>

                <input name="videos" placeholder="Number of videos (>10)" required>

                <input name="duration" placeholder="Duration in seconds (>20)" required>

                <button type="submit">Generate Mashup</button>
            </form>
        </div>
    </body>
    </html>
    """


@app.route("/download")
def download():
    return send_file("mashup.zip", as_attachment=True)


@app.route("/play")
def play():
    return send_file("result.mp3")


if __name__ == "__main__":
    import os
app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))

