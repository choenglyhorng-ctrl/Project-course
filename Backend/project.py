
import pymysql
from flask import Flask, redirect, render_template, request
app = Flask(__name__)

  
def get_db():
    conn = pymysql.connect(
        host="localhost",
        user="root",
        passwd="",
        database="project",
        cursorclass=pymysql.cursors.DictCursor,
    )
    return conn


@app.route("/")
def index():
    return "Hello welcome to my Project Course."

@app.route("/course")
def products():
    conn = get_db()
    cursor = conn.cursor()
    query = "SELECT * FROM courses"
    cursor.execute(query)
    courses = cursor.fetchall()
    cursor.close()
    return render_template("course.html", courses=courses)

# @app.route("/course")
# def products():
#     conn = get_db()
#     cursor = conn.cursor()
#     query = "SELECT * FROM `courses`"
#     cursor.execute(query)
#     courses = cursor.fetchall()
#     cursor.close()
#     conn.close()
#     return render_template("course.html", courses=courses)


@app.route("/show")
def show():
    return render_template("Add_NewCourse.html")


@app.route("/create", methods=["POST"])
def create():
    conn = get_db()
    cursor = conn.cursor()

    title = request.form["title"]
    description = request.form["description"]
    price = request.form["price"]
    video_url = request.form["video_url"]
    professor = request.form["professor"]

    query = """
    
        INSERT INTO courses (title, description, price, video_url, professor) 
        VALUES (%s, %s, %s, %s, %s)
        
    """

    cursor.execute(query, (title, description, price, video_url, professor))
    conn.commit()
    cursor.close()
    conn.close()

    return redirect("/course")

@app.route("/delete/<int:id>")
def delete(id):
    conn = get_db()
    cursor = conn.cursor()
    query = "DELETE FROM courses WHERE id = %s"
    cursor.execute(query, (id,))
    conn.commit()
    cursor.close()
    conn.close()
    return redirect("/course")


@app.route("/show-edit/<int:id>")
def show_edit(id):
    conn = get_db()
    cursor = conn.cursor()
    query = "SELECT * FROM courses WHERE id = %s"
    cursor.execute(query, (id,))
    course = cursor.fetchone()
    cursor.close()
    conn.close()
    return render_template("Edit_Course.html", course=course)


@app.route("/update/<int:id>", methods=["POST"])
def update(id):
    conn = get_db()
    cursor = conn.cursor()

    title = request.form["title"]
    description = request.form["description"]
    price = request.form["price"]
    video_url = request.form["video_url"]
    professor = request.form["professor"]

    query = """
        UPDATE courses SET 
        title = %s ,
        description = %s,
        price = %s,  
        video_url = %s,
        professor = %s
        WHERE id = %s
        """
    cursor.execute(

        query, (title, description, price, video_url, professor, id)

    )
    conn.commit()
    cursor.close()
    conn.close()
    return redirect("/course")
    
  
if __name__ == "__main__":
    app.run(debug=True)
