from flask import Flask, render_template
app = Flask(__name__)
@app.route("/")
def home():
    habitaciones = ["living 1", "dormitorio", "sala"]
    return render_template('casa.html', name="Sam")

if __name__ == "__name__":
    app.run(debug=True)
    
