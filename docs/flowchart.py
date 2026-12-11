"""สร้างภาพ docs/flowchart.png (ต้องติดตั้ง playwright)"""
from pathlib import Path

from playwright.sync_api import sync_playwright

BLUE, YELLOW, GREEN, RED, BLACK = "#4e88bb", "#ffc000", "#70ad47", "#ed7d31", "#222"
o = []
def text(x, y, lines, color="#fff", size=24):
    start = y - (len(lines) - 1) * 17
    for i, t in enumerate(lines):
        o.append(f'<text x="{x}" y="{start+i*34}" fill="{color}" font-size="{size}" text-anchor="middle" dominant-baseline="central">{t}</text>')
def pill(y, t, x=450):
    o.append(f'<rect x="{x-95}" y="{y-32}" width="190" height="64" rx="32" fill="{BLUE}"/>'); text(x, y, [t])
def box(y, lines, color, x=450):
    o.append(f'<rect x="{x-140}" y="{y-45}" width="280" height="90" fill="{color}"/>'); text(x, y, lines)
def diamond(y, lines):
    o.append(f'<path d="M450 {y-80} L600 {y} L450 {y+80} L300 {y}Z" fill="{YELLOW}"/>'); text(450, y, lines, "#222")
def line(pts, color=BLACK, arrow=True):
    m = f'marker-end="url(#a{color[1:]})"' if arrow else ""
    o.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="3" {m}/>')
def label(x, y, t, color):
    o.append(f'<rect x="{x-34}" y="{y-18}" width="68" height="36" fill="#fff"/>'); text(x, y, [t], color)

line("450,92 450,155"); line("450,245 450,310"); line("450,470 450,545", GREEN)
line("450,635 450,700"); line("450,860 450,935", GREEN)
line("300,390 150,390 150,200 308,200", RED)
line("600,780 750,780 750,933", RED)
line("450,1025 450,1095")
line("750,1025 750,1060 458,1060")
line("450,1185 450,1253")
pill(60, "เริ่มต้น")
box(200, ["กรอกใบสมัคร"], "#5b9bd5")
diamond(390, ["ข้อมูลถูกต้อง", "และไม่สมัครซ้ำ?"])
box(590, ["บันทึกใบสมัคร", "และออกรหัส"], GREEN)
diamond(780, ["เกรดถึงเกณฑ์", "ของสาขา?"])
box(980, ["ผ่านเบื้องต้น"], GREEN)
box(980, ["ไม่ผ่าน"], RED, 750)
box(1140, ["เจ้าหน้าที่ตรวจเอกสาร", "(แก้ผลได้)"], GREEN)
pill(1285, "สิ้นสุด")
label(450, 507, "ใช่", GREEN); label(220, 390, "ไม่", RED)
label(450, 897, "ใช่", GREEN); label(675, 780, "ไม่", RED)

defs = "".join(f'<marker id="a{c[1:]}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10Z" fill="{c}"/></marker>' for c in (BLACK, GREEN, RED))
svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="940" height="1345" font-family="Loma, sans-serif" font-weight="bold" style="background:#fff;display:block"><defs>{defs}</defs>{"".join(o)}</svg>'
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 940, "height": 1345}, device_scale_factor=2)
    pg.set_content("<body style='margin:0'>" + svg); pg.screenshot(path=str(Path(__file__).with_name("flowchart.png"))); b.close()
