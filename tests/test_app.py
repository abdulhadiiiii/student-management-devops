"""Automated tests for the Student Management System."""
from app.models import Student, db


def test_home_page_loads(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"Student Management System" in response.data


def test_add_student(client, sample):
    response = client.post("/add", data=sample, follow_redirects=True)
    assert response.status_code == 200
    assert b"Student added successfully." in response.data
    assert Student.query.count() == 1


def test_view_all_students(client, sample):
    client.post("/add", data=sample)
    other = dict(sample, name="Ali Khan", email="ali@example.com")
    client.post("/add", data=other)
    data = client.get("/api/students").get_json()
    assert len(data) == 2
    assert {s["name"] for s in data} == {"Abdul Hadi", "Ali Khan"}


def test_update_student(client, sample):
    client.post("/add", data=sample)
    student = Student.query.first()
    updated = dict(sample, name="Abdul Hadi Updated", semester="8")
    response = client.post(f"/edit/{student.id}", data=updated,
                           follow_redirects=True)
    assert b"Student updated successfully." in response.data
    db.session.refresh(student)
    assert student.name == "Abdul Hadi Updated"
    assert student.semester == 8


def test_delete_student(client, sample):
    client.post("/add", data=sample)
    student = Student.query.first()
    response = client.post(f"/delete/{student.id}", follow_redirects=True)
    assert b"Student deleted." in response.data
    assert Student.query.count() == 0


def test_duplicate_email_rejected(client, sample):
    client.post("/add", data=sample)
    response = client.post("/add", data=sample, follow_redirects=True)
    assert b"already exists" in response.data
    assert Student.query.count() == 1


def test_invalid_semester_rejected(client, sample):
    bad = dict(sample, semester="12")
    response = client.post("/add", data=bad, follow_redirects=True)
    assert b"Semester must be a number between 1 and 8." in response.data
    assert Student.query.count() == 0


def test_edit_missing_student_returns_404(client):
    assert client.get("/edit/999").status_code == 404


def test_health_and_version_endpoints(client):
    assert client.get("/health").get_json() == {"status": "ok"}
    assert "version" in client.get("/version").get_json()
