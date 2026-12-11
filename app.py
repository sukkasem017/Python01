import csv
import hmac
import io
import os
import secrets
import sqlite3
from datetime import datetime, timedelta, timezone

from flask import Flask, Response, abort, redirect, request, session, url_for

import config
import db
import views
from validators import validate

FIELDS = ["full_name", "national_id", "email", "phone", "program", "gpa", "consent"]


def create_app(db_path="admission.db", today=None):
    app = Flask(__name__)
    app.config.update(
        SECRET_KEY=os.environ.get("SECRET_KEY") or secrets.token_hex(32),
        SESSION_COOKIE_SAMESITE="Lax",
        MAX_CONTENT_LENGTH=64 * 1024,
        ADMIN_PASSWORD=os.environ.get("ADMIN_PASSWORD", ""),
    )
    db.init(db_path)
    today = today or (lambda: datetime.now(timezone(timedelta(hours=7))).date())

    @app.before_request
    def protect():
        token = session.setdefault("csrf", secrets.token_hex(16))
        if request.method == "POST" and not hmac.compare_digest(
                request.form.get("csrf", "").encode(), token.encode()):
            abort(400)

    @app.get("/")
    def home():
        return views.home()

    @app.route("/apply", methods=["GET", "POST"])
    def apply():
        if not config.OPEN_DATE <= today() <= config.CLOSE_DATE:
            return views.message("ปิดรับสมัคร", "ขณะนี้ไม่อยู่ในช่วงเวลารับสมัคร")
        data, errors = {}, {}
        if request.method == "POST":
            data = {k: request.form.get(k, "").strip() for k in FIELDS}
            errors = validate(data)
            if not errors:
                try:
                    session["last_code"] = db.add_application(db_path, data)
                    return redirect(url_for("success"))
                except sqlite3.IntegrityError:
                    errors["form"] = "เลขบัตรประชาชนนี้สมัครไว้แล้ว กรุณาติดต่อเจ้าหน้าที่"
        return views.apply_form(data, errors)

    @app.get("/success")
    def success():
        if "last_code" not in session:
            return redirect(url_for("apply"))
        rows = db.query(db_path, "SELECT * FROM applications WHERE code = ?", (session["last_code"],))
        if not rows:
            return redirect(url_for("apply"))
        return views.success(rows[0])

    @app.route("/status", methods=["GET", "POST"])
    def status():
        if request.method == "GET":
            return views.status_page()
        rows = db.query(
            db_path, "SELECT * FROM applications WHERE code = ? AND national_id = ?",
            (request.form.get("code", "").strip().upper(), request.form.get("national_id", "").strip()))
        if not rows:
            return views.status_page(error="ไม่พบใบสมัคร กรุณาตรวจสอบข้อมูล")
        return views.status_page(result=rows[0])

    @app.route("/admin", methods=["GET", "POST"])
    def admin():
        password = app.config["ADMIN_PASSWORD"]
        if request.method == "POST":
            given = request.form.get("password", "")
            if password and hmac.compare_digest(given.encode(), password.encode()):
                session["admin"] = True
                return redirect(url_for("admin"))
            return views.login("รหัสผ่านไม่ถูกต้อง" if password else "ยังไม่ได้ตั้งค่า ADMIN_PASSWORD")
        if not session.get("admin"):
            return views.login()
        return views.dashboard(db.query(db_path, "SELECT * FROM applications ORDER BY id DESC"))

    def require_admin():
        if not session.get("admin"):
            abort(403)

    @app.post("/admin/status/<int:app_id>")
    def set_status(app_id):
        require_admin()
        new = request.form.get("status")
        if new not in config.STATUSES:
            abort(400)
        db.query(db_path, "UPDATE applications SET status = ? WHERE id = ?", (new, app_id))
        return redirect(url_for("admin"))

    @app.get("/admin/export.csv")
    def export_csv():
        require_admin()

        def safe(value):
            # กันสูตรแปลกปลอมเมื่อเปิดไฟล์ใน Excel
            text = str(value)
            return "'" + text if text.startswith(("=", "+", "-", "@", "\t", "\r")) else text

        out = io.StringIO()
        writer = csv.writer(out)
        cols = ["code", "full_name", "national_id", "email", "phone", "program", "gpa", "status", "created_at"]
        writer.writerow(cols)
        for row in db.query(db_path, "SELECT * FROM applications ORDER BY id"):
            writer.writerow([safe(row[c]) for c in cols])
        return Response("﻿" + out.getvalue(), mimetype="text/csv",
                        headers={"Content-Disposition": "attachment; filename=applications.csv"})

    @app.post("/admin/logout")
    def logout():
        session.pop("admin", None)
        return redirect(url_for("home"))

    return app


app = create_app(os.environ.get("DB_PATH", "admission.db"))

if __name__ == "__main__":
    app.run()
