"""สร้างหน้าเว็บด้วย Python
ใช้ Markup(...).format(...) เพื่อ escape ข้อมูลจากผู้ใช้อัตโนมัติ (กัน XSS)
"""
from flask import session, url_for
from markupsafe import Markup

import config
from style import CSS

M = Markup


def join(parts):
    return M("").join(parts)


def layout(title, body):
    return M(
        "<!doctype html><html lang='th'><head><meta charset='utf-8'>"
        "<meta name='viewport' content='width=device-width,initial-scale=1'>"
        "<title>{title} | {uni}</title><style>{css}</style></head><body>"
        "<nav><div class='wrap'><b>🎓 {uni}</b><div>"
        "<a href='{home}'>หน้าแรก</a><a href='{apply}'>สมัครเรียน</a>"
        "<a href='{status}'>ตรวจสอบสถานะ</a></div></div></nav>"
        "{body}<footer>© {uni} · <a href='{admin}'>เจ้าหน้าที่</a></footer></body></html>"
    ).format(title=title, uni=config.UNIVERSITY, css=M(CSS), body=body,
             home=url_for("home"), apply=url_for("apply"),
             status=url_for("status"), admin=url_for("admin"))


def csrf():
    return M("<input type='hidden' name='csrf' value='{}'>").format(session["csrf"])


def thai_date(d):
    months = "ม.ค. ก.พ. มี.ค. เม.ย. พ.ค. มิ.ย. ก.ค. ส.ค. ก.ย. ต.ค. พ.ย. ธ.ค.".split()
    return f"{d.day} {months[d.month - 1]} {d.year + 543}"


def home():
    cards = join(
        M("<div class='card'><div class='icon'>{}</div><h3>{}</h3><p>{}</p><b>เกรดขั้นต่ำ {:.2f}</b></div>").format(
            icon, name, desc, config.MIN_GPA[code])
        for code, icon, name, desc in config.PROGRAMS)
    steps = join(
        M("<div class='card'><div class='code'>{}</div><h3>{}</h3><p>{}</p></div>").format(*s)
        for s in [("1", "กรอกใบสมัคร", "กรอกข้อมูลและเลือกสาขาที่สนใจ"),
                  ("2", "เก็บรหัสใบสมัคร", "ใช้คู่กับเลขบัตรประชาชน"),
                  ("3", "รู้ผลทันที", "ระบบคัดเลือกเบื้องต้นจากเกรด และตรวจสอบสถานะภายหลังได้")])
    return layout("หน้าแรก", M(
        "<header class='hero'><h1>เปิดรับสมัครนักศึกษาใหม่<br>ปีการศึกษา {year}</h1>"
        "<p>รับสมัคร {start} – {end}</p>"
        "<a class='btn' href='{apply}'>สมัครเรียนเลย</a>"
        "<a class='btn' href='{status}'>ตรวจสอบสถานะ</a></header>"
        "<main class='wrap'><h2>สาขาที่เปิดรับ</h2><div class='grid'>{cards}</div>"
        "<h2>ขั้นตอนการสมัคร</h2><div class='grid'>{steps}</div></main>"
    ).format(year=config.YEAR, start=thai_date(config.OPEN_DATE), end=thai_date(config.CLOSE_DATE),
             apply=url_for("apply"), status=url_for("status"), cards=cards, steps=steps))


def message(title, text):
    return layout(title, M("<main class='wrap'><div class='card form'><h2>{}</h2><p>{}</p></div></main>")
                  .format(title, text))


def field(name, label, data, errors, **attrs):
    extra = join(M(" {}='{}'").format(M(k), v) for k, v in attrs.items())
    return M("<label>{label}<input name='{name}' value='{value}' required{extra}></label>"
             "<div class='error'>{error}</div>").format(
        label=label, name=name, value=data.get(name, ""), extra=extra, error=errors.get(name, ""))


def apply_form(data, errors):
    options = join(
        M("<option value='{}' {}>{}</option>").format(
            code, "selected" if data.get("program") == code else "", name)
        for code, name in config.PROGRAM_NAMES.items())
    alert = M("<div class='alert'>{}</div>").format(errors["form"]) if "form" in errors else ""
    return layout("สมัครเรียน", M(
        "<main class='wrap'><form class='card form' method='post'><h2>ใบสมัครเรียน</h2>{alert}{csrf}"
        "{name}{nid}{email}{phone}"
        "<label>สาขาที่ต้องการสมัคร<select name='program' required>"
        "<option value=''>-- เลือกสาขา --</option>{options}</select></label><div class='error'>{perr}</div>"
        "{gpa}<label><input type='checkbox' name='consent' value='1' required>"
        "ยินยอมให้เก็บและใช้ข้อมูลนี้เพื่อการรับสมัคร</label><div class='error'>{cerr}</div>"
        "<button class='btn'>ส่งใบสมัคร</button></form></main>"
    ).format(
        alert=alert, csrf=csrf(), options=options,
        name=field("full_name", "ชื่อ-นามสกุล", data, errors, maxlength=100),
        nid=field("national_id", "เลขบัตรประชาชน 13 หลัก", data, errors, maxlength=13, inputmode="numeric"),
        email=field("email", "อีเมล", data, errors, type="email"),
        phone=field("phone", "เบอร์โทรศัพท์", data, errors, maxlength=10, inputmode="tel"),
        gpa=field("gpa", "เกรดเฉลี่ยสะสม (GPAX)", data, errors, type="number", step="0.01", min=0, max=4),
        perr=errors.get("program", ""), cerr=errors.get("consent", "")))


def success(row):
    return layout("สมัครสำเร็จ", M(
        "<main class='wrap'><div class='card form'><h2>✅ ส่งใบสมัครเรียบร้อย</h2>"
        "<p>รหัสใบสมัครของคุณ กรุณาจดหรือถ่ายภาพเก็บไว้</p><div class='code'>{}</div><p>ผลการคัดเลือก: {}</p>"
        "<p>เกรดขั้นต่ำของสาขา {:.2f} · เกรดของคุณ {:.2f}</p>"
        "<p>ผลนี้คำนวณจากข้อมูลที่กรอก เจ้าหน้าที่จะตรวจสอบเอกสารอีกครั้ง</p></div></main>"
    ).format(row["code"], badge(row["status"]), config.MIN_GPA[row["program"]], row["gpa"]))


def badge(status):
    return M("<span class='badge {}'>{}</span>").format(status, config.STATUSES[status])


def status_page(result=None, error=""):
    found = M("")
    if result:
        found = M("<div class='alert'><b>{}</b><br>สาขา{}<br>สถานะ: {}</div>").format(
            result["full_name"], config.PROGRAM_NAMES.get(result["program"], result["program"]),
            badge(result["status"]))
    return layout("ตรวจสอบสถานะ", M(
        "<main class='wrap'><form class='card form' method='post'><h2>ตรวจสอบสถานะ</h2>{}"
        "<label>รหัสใบสมัคร<input name='code' required></label>"
        "<label>เลขบัตรประชาชน<input name='national_id' maxlength='13' inputmode='numeric' required></label>"
        "<button class='btn'>ค้นหา</button><div class='error'>{}</div>{}</form></main>"
    ).format(csrf(), error, found))


def login(error=""):
    return layout("เจ้าหน้าที่", M(
        "<main class='wrap'><form class='card form' method='post'><h2>เข้าสู่ระบบเจ้าหน้าที่</h2>{}"
        "<label>รหัสผ่าน<input type='password' name='password' required></label>"
        "<button class='btn'>เข้าสู่ระบบ</button><div class='error'>{}</div></form></main>"
    ).format(csrf(), error))


def dashboard(rows):
    def actions(row):
        return join(
            M("<form method='post' action='{}'>{}<input type='hidden' name='status' value='{}'>"
              "<button class='{}'>{}</button></form> ").format(
                url_for("set_status", app_id=row["id"]), csrf(), value, cls, label)
            for value, cls, label in [("approved", "yes", "ผ่าน"), ("rejected", "no", "ไม่ผ่าน")])

    body = join(
        M("<tr><td>{}</td><td>{}</td><td>{}</td><td>{:.2f}</td><td>{}<br>{}</td><td>{}</td><td>{}</td></tr>").format(
            r["code"], r["full_name"], config.PROGRAM_NAMES.get(r["program"], r["program"]), r["gpa"],
            r["email"], r["phone"], badge(r["status"]), actions(r))
        for r in rows)
    return layout("จัดการใบสมัคร", M(
        "<main class='wrap'><h2>ใบสมัครทั้งหมด {} รายการ</h2>"
        "<p><a class='btn' href='{}'>ดาวน์โหลด CSV</a></p><br>"
        "<div class='table'><table><tr><th>รหัส</th><th>ชื่อ</th><th>สาขา</th><th>GPAX</th>"
        "<th>ติดต่อ</th><th>สถานะ</th><th>จัดการ</th></tr>{}</table></div><br>"
        "<form method='post' action='{}'>{}<button class='btn'>ออกจากระบบ</button></form></main>"
    ).format(len(rows), url_for("export_csv"), body, url_for("logout"), csrf()))
