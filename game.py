from flask import Flask, render_template_string, request
import random

app = Flask(__name__)

# Template HTML pastel
html_template = """
<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="UTF-8">
  <title>Batu Gunting Kertas</title>
  <style>
    body {
      font-family: "Segoe UI", Tahoma, Geneva, Verdana, sans-serif;
      background: linear-gradient(135deg, #a8edea, #fed6e3); /* pastel gradient */
      color: #444;
      text-align: center;
      padding: 40px;
      margin: 0;
    }

    h1 {
      font-size: 2.5rem;
      margin-bottom: 10px;
      color: #555;
      text-shadow: 1px 1px 3px rgba(255,255,255,0.7);
    }

    p {
      font-size: 1.1rem;
      margin-bottom: 30px;
      color: #666;
    }

    .choices {
      display: flex;
      justify-content: center;
      gap: 20px;
      margin-bottom: 30px;
      flex-wrap: wrap;
    }

    .choices button {
      padding: 15px 30px;
      border: none;
      border-radius: 12px;
      background: #fce1e4; /* soft pastel pink */
      color: #444;
      font-size: 1rem;
      font-weight: bold;
      cursor: pointer;
      transition: transform 0.2s, background 0.3s;
      box-shadow: 0 4px 8px rgba(0,0,0,0.1);
    }

    .choices button:nth-child(2) {
      background: #e0f7fa; /* pastel biru */
    }

    .choices button:nth-child(3) {
      background: #e6ee9c; /* pastel hijau */
    }

    .choices button:hover {
      background: #ffe0ac; /* pastel peach saat hover */
      transform: scale(1.05);
    }

    .result {
      font-size: 1.3rem;
      font-weight: bold;
      margin-top: 20px;
      padding: 15px;
      border-radius: 12px;
      background: rgba(255, 255, 255, 0.6);
      box-shadow: 0 2px 6px rgba(0,0,0,0.15);
      display: inline-block;
      color: #333;
    }

    footer {
      margin-top: 50px;
      font-size: 0.9rem;
      color: #777;
    }
  </style>
</head>
<body>
  <h1>Batu Gunting Kertas</h1>
  <p>Pilih salah satu dan lawan komputer!</p>

  <div class="choices">
    <form method="POST">
      <button type="submit" name="choice" value="Batu">🪨 Batu</button>
      <button type="submit" name="choice" value="Gunting">✂️ Gunting</button>
      <button type="submit" name="choice" value="Kertas">📄 Kertas</button>
    </form>
  </div>

  {% if result %}
  <div class="result">
    {{ result }}
  </div>
  {% endif %}

  <footer>
    Dibuat dengan ❤️ pakai Flask
  </footer>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    if request.method == "POST":
        user_choice = request.form["choice"]
        computer_choice = random.choice(["Batu", "Gunting", "Kertas"])

        if user_choice == computer_choice:
            result = f"🤝 Seri! Kamu dan komputer sama-sama memilih {user_choice}."
        elif (user_choice == "Batu" and computer_choice == "Gunting") or \
             (user_choice == "Gunting" and computer_choice == "Kertas") or \
             (user_choice == "Kertas" and computer_choice == "Batu"):
            result = f"🎉 Menang! Kamu memilih {user_choice}, komputer memilih {computer_choice}."
        else:
            result = f"😢 Kalah... Kamu memilih {user_choice}, komputer memilih {computer_choice}."

    return render_template_string(html_template, result=result)

if __name__ == "__main__":
    app.run(debug=True)
