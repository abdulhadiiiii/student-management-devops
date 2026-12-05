"""HTTP routes: the four CRUD functions plus health/version endpoints."""
from flask import (Blueprint, current_app, flash, jsonify, redirect,
                   render_template, request, url_for)

from .models import Student, db

bp = Blueprint("main", __name__)


def _read_form():
    """Read and validate the student form. Returns (data, error)."""
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip().lower()
    department = request.form.get("department", "").strip()
    semester = request.form.get("semester", "").strip()

    if not (name and email and department and semester):
        return None, "All fields are required."
    if "@" not in email:
        return None, "Please enter a valid email address."
    if not semester.isdigit() or not 1 <= int(semester) <= 8:
        return None, "Semester must be a number between 1 and 8."
    return {"name": name, "email": email, "department": department,
            "semester": int(semester)}, None


@bp.route("/")
def index():
    """View all students."""
    q = request.args.get("q", "").strip()
    query = Student.query
    if q:
        query = query.filter(Student.name.ilike(f"%{q}%"))
    students = query.order_by(Student.id).all()
    return render_template("index.html", students=students)


@bp.route("/add", methods=["POST"])
def add_student():
    """Add a student."""
    data, error = _read_form()
    if error:
        flash(error, "error")
        return redirect(url_for("main.index"))
    if Student.query.filter_by(email=data["email"]).first():
        flash("A student with this email already exists.", "error")
        return redirect(url_for("main.index"))
    db.session.add(Student(**data))
    db.session.commit()
    flash("Student added successfully.", "success")
    return redirect(url_for("main.index"))


@bp.route("/edit/<int:student_id>", methods=["GET", "POST"])
def edit_student(student_id):
    """Update student information."""
    student = db.get_or_404(Student, student_id)
    if request.method == "POST":
        data, error = _read_form()
        if error:
            flash(error, "error")
            return redirect(url_for("main.edit_student", student_id=student_id))
        clash = Student.query.filter_by(email=data["email"]).first()
        if clash and clash.id != student.id:
            flash("Another student already uses this email.", "error")
            return redirect(url_for("main.edit_student", student_id=student_id))
        for key, value in data.items():
            setattr(student, key, value)
        db.session.commit()
        flash("Student updated successfully.", "success")
        return redirect(url_for("main.index"))
    return render_template("edit.html", student=student)


@bp.route("/delete/<int:student_id>", methods=["POST"])
def delete_student(student_id):
    """Delete a student."""
    student = db.get_or_404(Student, student_id)
    db.session.delete(student)
    db.session.commit()
    flash("Student deleted.", "success")
    return redirect(url_for("main.index"))


@bp.route("/api/students")
def api_students():
    """JSON list of students (used for quick checks and testing)."""
    return jsonify([s.to_dict() for s in Student.query.order_by(Student.id)])


@bp.route("/health")
def health():
    """Liveness probe used by Docker health checks."""
    return jsonify(status="ok"), 200


@bp.route("/version")
def version():
    """Return the running application version."""
    return jsonify(version=current_app.config["APP_VERSION"])
