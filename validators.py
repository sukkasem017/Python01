import re

from config import PROGRAM_NAMES


def valid_thai_id(value: str) -> bool:
    """ตรวจเลขบัตรประชาชน 13 หลักด้วยเลขตรวจสอบ (check digit)"""
    if not re.fullmatch(r"[0-9]{13}", value):
        return False
    total = sum(int(d) * (13 - i) for i, d in enumerate(value[:12]))
    return (11 - total % 11) % 10 == int(value[12])


def validate(data: dict) -> dict:
    """คืนค่า {ชื่อช่อง: ข้อความผิดพลาด} ถ้าว่างแปลว่าข้อมูลถูกต้อง"""
    errors = {}
    if not 2 <= len(data["full_name"]) <= 100:
        errors["full_name"] = "กรุณากรอกชื่อ-นามสกุล (2-100 ตัวอักษร)"
    if not valid_thai_id(data["national_id"]):
        errors["national_id"] = "เลขบัตรประชาชนไม่ถูกต้อง"
    if len(data["email"]) > 120 or not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", data["email"]):
        errors["email"] = "อีเมลไม่ถูกต้อง"
    if not re.fullmatch(r"0[0-9]{8,9}", data["phone"]):
        errors["phone"] = "เบอร์โทรต้องขึ้นต้นด้วย 0 และมี 9-10 หลัก"
    if data["program"] not in PROGRAM_NAMES:
        errors["program"] = "กรุณาเลือกสาขา"
    try:
        gpa_ok = 0 <= float(data["gpa"]) <= 4
    except ValueError:
        gpa_ok = False
    if not gpa_ok:
        errors["gpa"] = "เกรดเฉลี่ยต้องอยู่ระหว่าง 0.00 - 4.00"
    if not data["consent"]:
        errors["consent"] = "กรุณายินยอมให้เก็บข้อมูลเพื่อการรับสมัคร"
    return errors
