from flask import Flask, request
import sqlite3

app = Flask(__name__)

@app.route("/")
def home():

    word = request.args.get("word", "")
    result = ""
    if word:
        con = sqlite3.connect("words.db")
        row = con.execute("SELECT synonym FROM words WHERE word = ?", (word,)).fetchone()
        con.close()
        if row:
            result = row[0]
        else:
            result = "Not found"


    return f"""

     <h1>Synonym Finder</h1>
    <form>
        <input name="word">
        <button>Search</button>

       
    </form>
    <p>{result}</p>
    """

app.run(host="0.0.0.0", port=5000)