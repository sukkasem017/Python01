# 🎓 เว็บไซต์รับสมัครนักศึกษา (Python + Flask + SQLite)

สมัครเรียนออนไลน์ ตรวจสอบสถานะ และหน้าเจ้าหน้าที่ (ตัดสินผล, ดาวน์โหลด CSV)

![หน้าแรก](docs/home.png)

## วิธีรันในเครื่อง (Python 3.10 ขึ้นไป)

```bash
python -m venv .venv
```

เปิดใช้งาน venv และตั้งรหัสผ่านเจ้าหน้าที่ (เปลี่ยน `your-password` เป็นรหัสของคุณ)

Windows (PowerShell):

```powershell
.venv\Scripts\Activate.ps1
$env:ADMIN_PASSWORD="your-password"
```

macOS / Linux:

```bash
source .venv/bin/activate
export ADMIN_PASSWORD="your-password"
```

ติดตั้งและรัน

```bash
pip install -r requirements.txt
python app.py
```

เปิด http://127.0.0.1:5000 (หน้าเจ้าหน้าที่อยู่ที่ `/admin`)

## การคัดเลือกอัตโนมัติ
ระบบเทียบเกรดเฉลี่ยที่กรอกกับเกณฑ์ขั้นต่ำของสาขา (`MIN_GPA` ใน `config.py`) แล้วแจ้งผลเบื้องต้นทันที
เจ้าหน้าที่ตรวจเอกสารและแก้ผลได้ที่หน้า `/admin`

## ปรับแต่ง
- ชื่อมหาวิทยาลัย สาขา และวันรับสมัคร: `config.py`
- สีและการตกแต่ง: `style.py`

## ผังการทำงาน
![Flowchart](docs/flowchart.png)

## การนำขึ้นออนไลน์
GitHub Pages รัน Python ไม่ได้ ต้องใช้โฮสต์ที่รัน Python ได้ เช่น Render หรือ PythonAnywhere
- Build: `pip install -r requirements.txt`
- Start (Linux): `gunicorn app:app`
- ตั้งตัวแปร `ADMIN_PASSWORD` และ `SECRET_KEY` (ข้อความสุ่มยาว ๆ)
- ต้องมีพื้นที่เก็บไฟล์ถาวรสำหรับ SQLite แล้วชี้ `DB_PATH` ไปที่นั่น ไม่เช่นนั้นข้อมูลอาจหายเมื่อรีสตาร์ท

## ก่อนใช้กับผู้สมัครจริง
ระบบนี้เก็บเลขบัตรประชาชน ควรใช้ HTTPS, ตั้ง `SESSION_COOKIE_SECURE`, จำกัดจำนวนครั้งที่ลองรหัสผ่าน,
เข้ารหัส/สำรองฐานข้อมูล และจัดทำประกาศความเป็นส่วนตัวตาม PDPA

## ทดสอบ
```bash
pip install pytest
python -m pytest
```
