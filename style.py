CSS = """
@import url('https://fonts.googleapis.com/css2?family=Prompt:wght@300;400;600;700&display=swap');
:root{--navy:#3b0764;--main:#7c3aed;--pink:#ec4899;--bg:#fdf4ff;--muted:#7e6a93}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Prompt',sans-serif;background:var(--bg);color:var(--navy);line-height:1.7}
a{color:var(--main);text-decoration:none}
.wrap{max-width:1040px;margin:auto;padding:0 20px}
nav{background:#fff;box-shadow:0 2px 12px #3b076412}
nav .wrap{display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px;padding-top:14px;padding-bottom:14px}
nav b{font-size:1.15rem}
nav a{margin-left:18px}
.hero{background:linear-gradient(120deg,#4c1d95,#9333ea 50%,#ec4899);color:#fff;text-align:center;padding:76px 20px}
.hero h1{font-size:clamp(1.8rem,5vw,3rem);line-height:1.35;margin-bottom:12px}
.btn{display:inline-block;background:var(--main);color:#fff;border:0;border-radius:99px;padding:11px 28px;font:600 1rem 'Prompt',sans-serif;cursor:pointer}
.btn:hover{filter:brightness(1.1)}
.hero .btn{background:#fff;color:var(--main);margin:22px 6px 0}
h2{margin:44px 0 18px;text-align:center}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:18px}
.card{background:#fff;border-radius:18px;padding:26px;box-shadow:0 8px 28px #6b21a814}
.card .icon{font-size:2.2rem}
.card p{color:var(--muted)}
.form{max-width:580px;margin:36px auto}
.form h2{margin-top:0}
label{display:block;margin-top:14px;font-weight:600}
input,select{width:100%;padding:11px 14px;margin-top:4px;border:1.5px solid #ead5f7;border-radius:10px;font:1rem 'Prompt',sans-serif;background:#fff}
input:focus,select:focus{outline:3px solid #7c3aed33;border-color:var(--main)}
input[type=checkbox]{width:auto;margin-right:8px}
.form .btn{width:100%;margin-top:22px}
.error{color:#c0265c;font-size:.9rem}
.alert{background:#fff4e5;border-radius:12px;padding:14px 18px;margin:18px 0}
.code{font-size:1.9rem;font-weight:700;color:var(--main);letter-spacing:2px;text-align:center}
.table{overflow-x:auto;background:#fff;border-radius:18px;padding:12px}
table{width:100%;border-collapse:collapse;white-space:nowrap}
th,td{padding:10px 12px;border-bottom:1px solid #f5e8fc;text-align:left}
td form{display:inline}
td button{border:0;border-radius:8px;padding:5px 12px;cursor:pointer;color:#fff;background:#15803d}
td button.no{background:#c0265c}
.badge{border-radius:99px;padding:3px 14px;font-size:.9rem;font-weight:600}
.pending{background:#fef3c7;color:#92400e}.approved{background:#dcfce7;color:#166534}.rejected{background:#ffe4e6;color:#9f1239}
.btn{background:linear-gradient(90deg,var(--main),#db2777)}
.hero .btn{background:#fff;color:#a21caf}
.card{border:2px solid transparent;background:linear-gradient(#fff,#fff) padding-box,linear-gradient(135deg,#d8b4fe,#f9a8d4) border-box}
.grid .card{transition:transform .2s,box-shadow .2s}
.grid .card:hover{transform:translateY(-6px);box-shadow:0 16px 36px #a21caf2b}
h2::after{content:'';display:block;width:64px;height:4px;border-radius:9px;margin:6px auto 0;background:linear-gradient(90deg,var(--main),var(--pink))}
footer{text-align:center;color:var(--muted);padding:48px 20px 28px;font-size:.9rem}
"""
