"""
โปรแกรม Flask สำหรับจัดการข้อมูลนักศึกษา
เชื่อมต่อกับ MySQL Database และทำ CRUD (เพิ่ม ดู แก้ไข ลบ)
"""

from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
import mysql.connector
from mysql.connector import Error
from config import DB_CONFIG

# สร้างแอพ Flask
app = Flask(__name__)
app.secret_key = "your-secret-key-here-change-in-production"


def get_db_connection():
    """
    ฟังก์ชันสำหรับเชื่อมต่อกับ MySQL Database
    คืนค่า: connection object ถ้าเชื่อมต่อสำเร็จ, None ถ้าเชื่อมต่อไม่สำเร็จ
    """
    try:
        connection = mysql.connector.connect(**DB_CONFIG)
        return connection
    except Error as e:
        print(f"เกิดข้อผิดพลาดในการเชื่อมต่อ MySQL: {e}")
        return None


def close_db_connection(connection, cursor=None):
    """
    ฟังก์ชันสำหรับปิดการเชื่อมต่อ Database
    connection: การเชื่อมต่อที่จะปิด
    cursor: cursor ที่จะปิด (ถ้ามี)
    """
    if cursor:
        cursor.close()
    if connection and connection.is_connected():
        connection.close()


@app.route("/")
def index():
    """หน้าแรก - ไปที่หน้ารายชื่อนักศึกษาทันที"""
    return redirect(url_for("list_students"))


@app.route("/students")
def list_students():
    """หน้าแสดงรายชื่อนักศึกษาทั้งหมด (มีระบบแบ่งหน้า)"""

    # รับเลขหน้าจาก URL (ถ้าไม่มีให้เป็นหน้า 1)
    page = request.args.get("page", 1, type=int)
    per_page = 10  # แสดง 10 คนต่อ 1 หน้า

    # เชื่อมต่อกับ Database
    connection = get_db_connection()
    if not connection:
        flash("ไม่สามารถเชื่อมต่อ Database ได้", "error")
        return render_template("error.html", message="ไม่สามารถเชื่อมต่อ Database ได้")

    try:
        cursor = connection.cursor(dictionary=True)

        # นับจำนวนนักศึกษาทั้งหมด
        cursor.execute("SELECT COUNT(*) as total FROM students")
        total_students = cursor.fetchone()["total"]

        # คำนวณว่ามีกี่หน้าทั้งหมด
        total_pages = (total_students + per_page - 1) // per_page

        # ตรวจสอบว่าหน้าที่ขออยู่ในช่วงที่ถูกต้องหรือไม่
        if page < 1:
            page = 1
        elif page > total_pages and total_pages > 0:
            page = total_pages

        # คำนวณว่าต้องข้ามกี่แถว
        offset = (page - 1) * per_page

        # ดึงข้อมูลนักศึกษาสำหรับหน้านี้
        cursor.execute(
            "SELECT * FROM students ORDER BY id LIMIT %s OFFSET %s", (per_page, offset)
        )
        students = cursor.fetchall()

        # ส่งข้อมูลไปแสดงในหน้าเว็บ
        return render_template(
            "students.html",
            students=students,
            page=page,
            total_pages=total_pages,
            total_students=total_students,
            per_page=per_page,
        )
    except Error as e:
        flash(f"เกิดข้อผิดพลาดในการดึงข้อมูล: {e}", "error")
        return render_template("error.html", message=str(e))
    finally:
        # ปิดการเชื่อมต่อเมื่อใช้งานเสร็จ
        close_db_connection(connection, cursor)


@app.route("/student/<int:student_id>")
def view_student(student_id):
    """หน้าแสดงข้อมูลนักศึกษา 1 คน"""

    # เชื่อมต่อกับ Database
    connection = get_db_connection()
    if not connection:
        flash("ไม่สามารถเชื่อมต่อ Database ได้", "error")
        return redirect(url_for("list_students"))

    try:
        cursor = connection.cursor(dictionary=True)

        # ค้นหานักศึกษาจาก ID
        cursor.execute("SELECT * FROM students WHERE id = %s", (student_id,))
        student = cursor.fetchone()

        if student:
            # ถ้าเจอให้แสดงข้อมูล
            return render_template("student_detail.html", student=student)
        else:
            # ถ้าไม่เจอให้แสดงข้อความ error
            flash("ไม่พบข้อมูลนักศึกษา", "error")
            return redirect(url_for("list_students"))
    except Error as e:
        flash(f"เกิดข้อผิดพลาด: {e}", "error")
        return redirect(url_for("list_students"))
    finally:
        close_db_connection(connection, cursor)


@app.route("/student/add", methods=["GET", "POST"])
def add_student():
    """หน้าเพิ่มนักศึกษาใหม่"""

    # ถ้ากดปุ่มบันทึก (POST)
    if request.method == "POST":
        connection = get_db_connection()
        if not connection:
            flash("ไม่สามารถเชื่อมต่อ Database ได้", "error")
            return redirect(url_for("list_students"))

        try:
            cursor = connection.cursor()

            # คำสั่ง SQL สำหรับเพิ่มข้อมูล
            sql = """INSERT INTO students
                     (student_id, first_name, last_name, email, phone, major, year_level, gpa, enrollment_date, status)
                     VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"""

            # รวบรวมข้อมูลจากฟอร์ม
            values = (
                request.form["student_id"],
                request.form["first_name"],
                request.form["last_name"],
                request.form["email"],
                request.form.get("phone", ""),
                request.form.get("major", ""),
                request.form.get("year_level", 1),
                request.form.get("gpa", 0.0),
                request.form.get("enrollment_date"),
                request.form.get("status", "Active"),
            )

            # บันทึกข้อมูลลง Database
            cursor.execute(sql, values)
            connection.commit()

            flash("เพิ่มข้อมูลนักศึกษาสำเร็จ!", "success")
            return redirect(url_for("list_students"))
        except Error as e:
            flash(f"เกิดข้อผิดพลาด: {e}", "error")
            return render_template("student_form.html", action="add")
        finally:
            close_db_connection(connection, cursor)

    # ถ้าเปิดหน้าครั้งแรก (GET) ให้แสดงฟอร์ม
    return render_template("student_form.html", action="add")


@app.route("/student/edit/<int:student_id>", methods=["GET", "POST"])
def edit_student(student_id):
    """หน้าแก้ไขข้อมูลนักศึกษา"""

    connection = get_db_connection()
    if not connection:
        flash("ไม่สามารถเชื่อมต่อ Database ได้", "error")
        return redirect(url_for("list_students"))

    # ถ้ากดปุ่มบันทึก (POST)
    if request.method == "POST":
        try:
            cursor = connection.cursor()

            # คำสั่ง SQL สำหรับแก้ไขข้อมูล
            sql = """UPDATE students
                     SET student_id=%s, first_name=%s, last_name=%s, email=%s,
                         phone=%s, major=%s, year_level=%s, gpa=%s, enrollment_date=%s, status=%s
                     WHERE id=%s"""

            # รวบรวมข้อมูลจากฟอร์ม
            values = (
                request.form["student_id"],
                request.form["first_name"],
                request.form["last_name"],
                request.form["email"],
                request.form.get("phone", ""),
                request.form.get("major", ""),
                request.form.get("year_level", 1),
                request.form.get("gpa", 0.0),
                request.form.get("enrollment_date"),
                request.form.get("status", "Active"),
                student_id,
            )

            # อัปเดตข้อมูลใน Database
            cursor.execute(sql, values)
            connection.commit()

            flash("แก้ไขข้อมูลสำเร็จ!", "success")
            return redirect(url_for("view_student", student_id=student_id))
        except Error as e:
            flash(f"เกิดข้อผิดพลาด: {e}", "error")
        finally:
            close_db_connection(connection, cursor)

    # ถ้าเปิดหน้าครั้งแรก (GET) ให้ดึงข้อมูลเดิมมาแสดงในฟอร์ม
    try:
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM students WHERE id = %s", (student_id,))
        student = cursor.fetchone()

        if student:
            return render_template("student_form.html", action="edit", student=student)
        else:
            flash("ไม่พบข้อมูลนักศึกษา", "error")
            return redirect(url_for("list_students"))
    except Error as e:
        flash(f"เกิดข้อผิดพลาด: {e}", "error")
        return redirect(url_for("list_students"))
    finally:
        close_db_connection(connection, cursor)


@app.route("/student/delete/<int:student_id>", methods=["POST"])
def delete_student(student_id):
    """ฟังก์ชันสำหรับลบนักศึกษา"""

    connection = get_db_connection()
    if not connection:
        flash("ไม่สามารถเชื่อมต่อ Database ได้", "error")
        return redirect(url_for("list_students"))

    try:
        cursor = connection.cursor()

        # ลบข้อมูลจาก Database
        cursor.execute("DELETE FROM students WHERE id = %s", (student_id,))
        connection.commit()

        flash("ลบข้อมูลนักศึกษาสำเร็จ!", "success")
    except Error as e:
        flash(f"เกิดข้อผิดพลาด: {e}", "error")
    finally:
        close_db_connection(connection, cursor)

    return redirect(url_for("list_students"))


@app.route("/api/students")
def api_students():
    """API สำหรับดึงข้อมูลนักศึกษาทั้งหมดในรูปแบบ JSON"""

    connection = get_db_connection()
    if not connection:
        return jsonify({"error": "ไม่สามารถเชื่อมต่อ Database ได้"}), 500

    try:
        cursor = connection.cursor(dictionary=True)

        # ดึงข้อมูลนักศึกษาทั้งหมด
        cursor.execute("SELECT * FROM students ORDER BY id")
        students = cursor.fetchall()

        # แปลงวันที่เป็น string เพื่อให้ส่งเป็น JSON ได้
        for student in students:
            if student.get("enrollment_date"):
                student["enrollment_date"] = str(student["enrollment_date"])

        return jsonify({"students": students, "count": len(students)})
    except Error as e:
        return jsonify({"error": str(e)}), 500
    finally:
        close_db_connection(connection, cursor)


@app.route("/api/student/<int:student_id>")
def api_student(student_id):
    """API สำหรับดึงข้อมูลนักศึกษา 1 คนในรูปแบบ JSON"""

    connection = get_db_connection()
    if not connection:
        return jsonify({"error": "ไม่สามารถเชื่อมต่อ Database ได้"}), 500

    try:
        cursor = connection.cursor(dictionary=True)

        # ค้นหานักศึกษาจาก ID
        cursor.execute("SELECT * FROM students WHERE id = %s", (student_id,))
        student = cursor.fetchone()

        if student:
            # แปลงวันที่เป็น string เพื่อให้ส่งเป็น JSON ได้
            if student.get("enrollment_date"):
                student["enrollment_date"] = str(student["enrollment_date"])
            return jsonify(student)
        else:
            return jsonify({"error": "ไม่พบข้อมูลนักศึกษา"}), 404
    except Error as e:
        return jsonify({"error": str(e)}), 500
    finally:
        close_db_connection(connection, cursor)


# รันโปรแกรม
if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
