from flask import Flask,render_template,request,redirect
import sqlite3
app = Flask(__name__)

def get_db():
    return sqlite3.connect('notes.db')

@app.route('/')
def index():
    conn=get_db()
    notes = conn.execute("select * from notes").fetchall()
    conn.close()
    return render_template('index.html',notes=notes)

@app.route('/add', methods=['POST'])
def add():
    title=request.form['title']
    content = request.form['content']
    conn = get_db()
    conn.execute("insert into notes (title,content)values(?,?)",(title,content))
    conn.commit()
    conn.close()

    return redirect("/")

@app.route('/delete/<int:id>')
def delete(id):
    conn =get_db()
    conn.execute("delete from notes where id =?",(id))
    conn.commit()
    conn.close()
    return redirect('/')
if __name__== '__main__':
    app.run(debug=True)

    



