import re
from datetime import date

import pytest

from app import create_app
from validators import valid_thai_id

GOOD = {"full_name": "ทดสอบ ระบบ", "national_id": "1234567890121", "email": "a@example.com",
        "phone": "0812345678", "program": "cs", "gpa": "3.50", "consent": "1"}


def make(tmp_path, day=date(2027, 1, 15)):
    app = create_app(str(tmp_path / "t.db"), today=lambda: day)
    app.config.update(TESTING=True, ADMIN_PASSWORD="pw")
    return app.test_client()


def post(client, url, **data):
    page = client.get("/status").get_data(as_text=True)
    data["csrf"] = re.search(r"name='csrf' value='(\w+)'", page).group(1)
    return client.post(url, data=data, follow_redirects=True)


def test_thai_id():
    assert valid_thai_id("1234567890121")
    assert not valid_thai_id("1234567890123")


def test_full_flow(tmp_path):
    c = make(tmp_path)
    html = post(c, "/apply", **GOOD).get_data(as_text=True)
    code = re.search(r"AP[0-9A-F]{8}", html).group(0)
    assert "สมัครไว้แล้ว" in post(c, "/apply", **GOOD).get_data(as_text=True)
    assert "ผ่านการคัดเลือกเบื้องต้น" in post(c, "/status", code=code, national_id=GOOD["national_id"]).get_data(as_text=True)
    assert "ใบสมัครทั้งหมด 1" in post(c, "/admin", password="pw").get_data(as_text=True)
    post(c, "/admin/status/1", status="rejected")
    assert "ไม่ผ่านการคัดเลือก" in post(c, "/status", code=code, national_id=GOOD["national_id"]).get_data(as_text=True)
    assert code in c.get("/admin/export.csv").get_data(as_text=True)


def test_security(tmp_path):
    c = make(tmp_path)
    assert c.post("/apply", data=GOOD).status_code == 400  # ไม่มี CSRF token
    assert c.get("/admin/export.csv").status_code == 403
    assert post(c, "/admin/status/1", status="approved").status_code == 403
    html = post(c, "/apply", **{**GOOD, "full_name": "<script>x</script>", "gpa": "9"}).get_data(as_text=True)
    assert "<script>x" not in html


@pytest.mark.parametrize("day", [date(2026, 11, 30), date(2027, 4, 1)])
def test_closed(tmp_path, day):
    assert "ปิดรับสมัคร" in make(tmp_path, day).get("/apply").get_data(as_text=True)


@pytest.mark.parametrize("gpa, expected", [("3.00", "ผ่านการคัดเลือกเบื้องต้น"), ("2.99", "ไม่ผ่านการคัดเลือก")])
def test_auto_decision(tmp_path, gpa, expected):
    html = post(make(tmp_path), "/apply", **{**GOOD, "program": "nu", "gpa": gpa}).get_data(as_text=True)
    assert f"'>{expected}</span>" in html
