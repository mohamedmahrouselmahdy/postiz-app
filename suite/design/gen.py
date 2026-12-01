ICON={
'pub':'<svg viewBox="0 0 24 24"><path d="M3 11l18-8-8 18-2-8-8-2z"/></svg>',
'grp':'<svg viewBox="0 0 24 24"><circle cx="9" cy="8" r="3.2"/><circle cx="17" cy="9" r="2.4"/><path d="M3 20c0-3.5 2.7-6 6-6s6 2.5 6 6M15 14.5c3 0 6 1.7 6 5.5"/></svg>',
'chat':'<svg viewBox="0 0 24 24"><path d="M4 5h16v11H9l-5 4z"/></svg>'}
CARDS=[('pub','النشر والجدولة','فيسبوك • إنستجرام • يوتيوب • تيك توك','/publish/'),
('grp','جروبات فيسبوك','نشر يدوي بمساعدة وتتبّع','/groups.html'),
('chat','رسائل العملاء','ردود وشات وواتساب','/inbox/')]
THEMES={
'A':'''body{background:radial-gradient(circle at 20% 0,#1b3a8a 0,#0b1220 55%);color:#fff}
.card{background:rgba(255,255,255,.08);backdrop-filter:blur(12px);border:1px solid rgba(255,255,255,.15);color:#fff}
.ic{background:linear-gradient(135deg,#3b82f6,#8b5cf6)}.sub{color:#b7c3e0}''',
'B':'''body{background:#f4f7fb;color:#0f1b3d}
.card{background:#fff;box-shadow:0 8px 24px rgba(15,27,61,.08);color:#0f1b3d}
.ic{background:#e8f0ff}.ic svg{stroke:#1d4ed8!important}.sub{color:#5b6b8c}''',
'C':'''body{background:#fff7ed;color:#2b1a05}
.card{color:#fff;border-radius:26px}.c0{background:linear-gradient(135deg,#ff7a18,#ff3d6e)}.c1{background:linear-gradient(135deg,#7c3aed,#2563eb)}.c2{background:linear-gradient(135deg,#059669,#10b981)}
.ic{background:rgba(255,255,255,.25)}.sub{color:rgba(255,255,255,.88)}'''}
BASE='''*{box-sizing:border-box}body{margin:0;font-family:"Segoe UI",Tahoma,sans-serif;padding:28px 16px;min-height:100vh;text-align:center}
.logo{width:76px;height:76px;border-radius:22px;margin:6px auto 10px;display:grid;place-items:center;background:linear-gradient(135deg,#0b5cff,#7c3aed);animation:pop .8s ease both,float 4s ease-in-out infinite .8s}
.logo svg{width:42px;height:42px;stroke:#fff;fill:none;stroke-width:1.8}
h1{margin:6px 0 2px;font-size:30px}.tag{opacity:.7;margin-bottom:22px}
.card{display:flex;align-items:center;gap:14px;max-width:420px;margin:14px auto;padding:16px;border-radius:20px;text-decoration:none;text-align:right;opacity:0;animation:up .6s ease forwards;transition:transform .2s}
.card:active{transform:scale(.97)}.card:nth-of-type(1){animation-delay:.15s}.card:nth-of-type(2){animation-delay:.3s}.card:nth-of-type(3){animation-delay:.45s}
.ic{flex:none;width:56px;height:56px;border-radius:16px;display:grid;place-items:center}.ic svg{width:28px;height:28px;stroke:#fff;fill:none;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.t{font-size:19px;font-weight:700}.sub{font-size:13px;margin-top:3px}.arr{margin-inline-start:auto;opacity:.6;font-size:22px}
@keyframes up{from{opacity:0;transform:translateY(24px)}to{opacity:1;transform:none}}@keyframes pop{from{transform:scale(.3);opacity:0}to{transform:scale(1);opacity:1}}@keyframes float{50%{transform:translateY(-5px)}}'''
for k,css in THEMES.items():
    cards=''.join(f'<a class="card c{i}" href="{h}"><div class="ic">{ICON[ic]}</div><div><div class="t">{t}</div><div class="sub">{s}</div></div><div class="arr">‹</div></a>' for i,(ic,t,s,h) in enumerate(CARDS))
    html=f'<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>بست سوشيال</title><link rel="manifest" href="/manifest.webmanifest"><style>{BASE}{css}</style></head><body><div class="logo"><svg viewBox="0 0 24 24"><path d="M4 12a8 8 0 0116 0M7 12a5 5 0 0110 0M12 12v8" stroke-linecap="round"/><circle cx="12" cy="12" r="1.5"/></svg></div><h1>بست سوشيال</h1><div class="tag">The Best Technology</div>{cards}<script>if("serviceWorker" in navigator)navigator.serviceWorker.register("/sw.js")</script></body></html>'
    open(f'option{k}.html','w').write(html)
