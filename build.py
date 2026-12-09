V="1.0.1"
def ic(p,c=""):return f'<svg class="ic {c}" viewBox="0 0 24 24" aria-hidden="true">{p}</svg>'
I={
"tooth":'<path d="M7 3c-2.5 0-4 2-4 4.5 0 2 1 3.5 1.5 5.5.6 2.5.7 7 2.5 7 1.7 0 1.5-4 3-4h2c1.5 0 1.300 4 3 4 1.800 0 1.900-4.5 2.5-7 .5-2 1.5-3.5 1.5-5.5C21 5 19.5 3 17 3c-2 0-2.5 1-5 1S9 3 7 3z"/>',
"shield":'<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
"users":'<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c0-3.5 3-6 6.5-6s6.5 2.5 6.5 6"/><circle cx="17.5" cy="9" r="2.5"/><path d="M17 14c3 0 4.5 2 4.5 5"/>',
"cal":'<rect x="3" y="5" width="18" height="16" rx="3"/><path d="M8 3v4M16 3v4M3 10h18M8 14h2M12 14h2M16 14h2M8 17h2M12 17h2"/>',
"arrow":'<path d="M5 12h14M13 6l6 6-6 6"/>',
"chip":'<rect x="5" y="5" width="14" height="14" rx="3"/><path d="M9 2v3M15 2v3M9 19v3M15 19v3M2 9h3M2 15h3M19 9h3M19 15h3"/>',
"check":'<path d="M5 12.5l4.5 4.5L19 7.5"/>',
"phone":'<path d="M5 4h4l2 5-2.5 1.5a11 11 0 005 5L15 13l5 2v4a2 2 0 01-2 2A16 16 0 013 6a2 2 0 012-2z"/>',
"pin":'<path d="M12 21s-7-6-7-11a7 7 0 0114 0c0 5-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
"mail":'<rect x="3" y="5" width="18" height="14" rx="3"/><path d="M3 8l9 6 9-6"/>',
"clock":'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
"plus":'<path d="M12 5v14M5 12h14"/>',
"img":'<rect x="3" y="4" width="18" height="16" rx="3"/><circle cx="9" cy="10" r="2"/><path d="M21 16l-5-5-8 9"/>',
"star":'<path d="M12 2.5l2.900 6 6.600.9-4.800 4.600 1.200 6.5L12 17.400 6.100 20.5l1.200-6.5L2.5 9.400l6.600-.9z"/>',
"heart":'<path d="M12 20s-8-5-8-11a4.5 4.5 0 018-2.800A4.5 4.5 0 0120 9c0 6-8 11-8 11z"/>',
"spark":'<path d="M12 3l1.800 5.200L19 10l-5.200 1.800L12 17l-1.800-5.200L5 10l5.200-1.800zM19 16l.8 2.200L22 19l-2.200.8L19 22l-.8-2.200L16 19l2.200-.8z"/>',
"smile":'<circle cx="12" cy="12" r="9"/><path d="M8 14c1 1.5 2.5 2.200 4 2.200s3-.7 4-2.200M9 9.5h.01M15 9.5h.01"/>',
"drop":'<path d="M12 3s6 6.5 6 11a6 6 0 01-12 0c0-4.5 6-11 6-11z"/>',
"child":'<circle cx="12" cy="7" r="3.5"/><path d="M5 21c0-4 3-7 7-7s7 3 7 7"/>',
"tool":'<path d="M14.5 6.5a4 4 0 005 5L21 13l-3 3-1.5-1.5L8 23l-3-3 8.5-8.5L12 10l-1.5-1.5 3-3z" transform="scale(.9) translate(1 0)"/>',
}
WA='<svg viewBox="0 0 24 24" role="img" aria-label="WhatsApp"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z"/></svg>'
S=[("General Dentistry","tooth","Check-ups, cleaning, fillings and preventive care for the whole family.","gen"),
("Dental Implants","chip","Permanent, natural-looking replacement for missing teeth.","adv"),
("Smile Correction (Aligners)","smile","Clear aligners and braces to straighten teeth comfortably.","cos"),
("Cosmetic Dentistry","spark","Whitening, veneers and smile makeovers tailored to you.","cos"),
("Root Canal Treatment","tool","Painless, single-visit RCT to save your natural tooth.","gen"),
("Pediatric Dentistry","child","Gentle, friendly care that keeps children smiling.","gen"),
("Teeth Whitening","drop","Safe, professional whitening for several shades brighter teeth.","cos"),
("Crowns & Bridges","shield","Durable restorations that look and feel like natural teeth.","adv")]
def ph(l="Image placeholder"):return f'<div class="ph" role="img" aria-label="{l}">{ic(I["img"])}<small>{l}</small></div>'
NAV=[("index.html","Home"),("about.html","About"),("treatments.html","Treatments"),("dental-cases.html","Dental Cases"),("contact.html","Contact")]
def head(page,title,desc):
    li=""
    for h,n in NAV:
        on=' class="on"' if h==page else ""
        if n=="Treatments":
            sub="".join(f'<li><a href="treatments.html#t{i}">{s[0]}</a></li>' for i,s in enumerate(S[:6]))
            li+=f'<li class="dd"><a href="{h}"{on}>{n} {ic("<path d=\"M6 9l6 6 6-6\"/>")}</a><ul>{sub}</ul></li>'
        else:li+=f'<li><a href="{h}"{on}>{n}</a></li>'
    return f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>{title}</title><meta name="description" content="{desc}"><meta name="theme-color" content="#2f8f1f">
<link rel="icon" href="assets/logo.jpg?v={V}"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap">
<link rel="stylesheet" href="css/style.css?v={V}"></head><body>
<header><div class="wrap nav"><a class="logo" href="index.html" aria-label="Wing's Dental Care home"><img src="assets/logo.jpg?v={V}" alt="Wing's Dental Care logo" width="140" height="46"></a>
<button class="burger" aria-label="Toggle menu" aria-expanded="false"><span></span></button>
<ul class="links">{li}<li><a class="btn" href="contact.html">{ic(I["cal"])}Book Appointment</a></li></ul></div></header><main>'''
def foot():
    return f'''</main><footer><div class="wrap"><div class="fg"><div><a class="logo" href="index.html"><img src="assets/logo.jpg?v={V}" alt="Wing's Dental Care logo" width="140" height="46" loading="lazy"></a><p>Comprehensive dental care with a focus on precision, comfort and long-term oral health.</p></div>
<div><h3>Explore</h3><ul>{"".join(f'<li><a href="{h}">{n}</a></li>' for h,n in NAV)}</ul></div>
<div><h3>Treatments</h3><ul>{"".join(f'<li><a href="treatments.html#t{i}">{s[0]}</a></li>' for i,s in enumerate(S[:5]))}</ul></div>
<div><h3>Contact</h3><ul><li>{ic(I["pin"])} Your clinic address, City</li><li>{ic(I["phone"])} +91 99999 99999</li><li>{ic(I["clock"])} Mon–Sat, 10 am – 8 pm</li></ul></div></div>
<p class="copy">© <span class="yr">2026</span> Wing's Dental Care. All rights reserved.</p></div></footer>
<a class="wafab" data-wa href="#" aria-label="Chat on WhatsApp">{WA}</a><script src="js/main.js?v={V}" defer></script></body></html>'''
def hd(e,t,p=""):return f'<div class="sec-h rv"><p class="eyebrow">{e}</p><h2>{t}</h2>{"<p>"+p+"</p>" if p else ""}</div>'
def tcard(i,s):return f'<a class="card rv" href="treatments.html#t{i}" data-cat="{s[3]}"><div class="im">{ph(s[0])}</div><div class="bd"><div class="row"><h3>{s[0]}</h3>{ic(I["arrow"])}</div><p>{s[2]}</p></div></a>'
def cta():return f'<section><div class="wrap"><div class="band rv"><h2>Ready for a healthier smile?</h2><p>Book your visit in minutes — or message us on WhatsApp and we will reply quickly.</p><div class="cta"><a class="btn" style="background:#fff;color:var(--gd);border-color:#fff" href="contact.html">{ic(I["cal"])}Book Appointment</a><a class="btn o" data-wa href="#">{WA.replace("<svg","<svg class=\'ic\' style=\'fill:currentColor;stroke:none\'")}WhatsApp Us</a></div></div></div></section>'
def write(f,t):open(f,"w").write(t)

# HOME
trust=[("tooth","Experienced Dental Surgeon","BDS, Ex Senior Resident"),("shield","Safe &amp; Sterile Care","International protocols"),("chip","Advanced Technology","Modern dental equipment"),("users","Personalized Treatment","For every age group")]
why=[("heart","Gentle Approach","Pain-free techniques and a calm environment."),("shield","Strict Sterilization","Hospital-grade protocols on every instrument."),("chip","Modern Equipment","Digital X-rays and precision tools."),("clock","Flexible Timings","Easy appointments, including evenings.")]
steps=[("Book","Pick a slot online or on WhatsApp."),("Consult","Complete check-up and honest advice."),("Treat","Comfortable, precise treatment."),("Follow-up","Aftercare to keep results lasting.")]
revs=[("Aarav S.","Very gentle and professional. My root canal was completely painless."),("Priya M.","Clean clinic and clear explanations. My kids love coming here."),("Rohan K.","Got my aligners here. Great results and great communication.")]
faq=[("Is dental treatment painful?","We use modern anesthesia and gentle techniques so most procedures are comfortable."),("How often should I visit?","A check-up and cleaning every six months is recommended."),("Do you treat children?","Yes, we offer friendly pediatric dental care."),("How do I book an appointment?","Use the Book Appointment button or message us on WhatsApp.")]
h=head("index.html","Wing's Dental Care | Healthy Smile, Confident You","Advanced dental care with precision, comfort and long-term oral health.")
h+=f'''<section class="hero"><div class="wrap"><div><p class="eyebrow">Advanced Dental Care</p><h1><span class="l"><span>Healthy Smile,</span></span><span class="l"><span>Confident You</span></span></h1><p class="lead">Comprehensive dental care with a focus on precision, comfort and long-term oral health.</p><div class="cta"><a class="btn" href="contact.html">{ic(I["cal"])}Book Appointment</a><a class="btn o" href="treatments.html">Our Treatments {ic(I["arrow"])}</a></div></div>
<div class="hv">{ph("Clinic hero image")}<div class="badge b1">{ic(I["shield"])}Sterile &amp; Safe</div><div class="badge b2">{ic(I["star"])}Trusted Care</div></div></div></section>
<section class="trust"><div class="wrap"><ul class="rv">{"".join(f'<li>{ic(I[a])}<div><b>{b}</b><span>{c}</span></div></li>' for a,b,c in trust)}</ul></div></section>
<section><div class="wrap">{hd("Our Treatments","Comprehensive Dental Solutions","From routine care to advanced procedures, we offer a full range of dental treatments under one roof.")}<div class="grid g4">{"".join(tcard(i,s) for i,s in enumerate(S[:4]))}</div><p style="text-align:center;margin-top:2rem"><a class="btn o" href="treatments.html">View all treatments {ic(I["arrow"])}</a></p></div></section>
<section class="soft"><div class="wrap split"><div class="rv">{ph("Doctor portrait")}</div><div class="rv"><p class="eyebrow">About the Clinic</p><h2>Care built on skill, trust and comfort</h2><p>Wing's Dental Care combines clinical experience with modern technology to deliver treatment that is precise, comfortable and built to last.</p><ul class="chk">{"".join(f'<li>{ic(I["check"])}{t}</li>' for t in ["Experienced BDS surgeon, ex senior resident","International sterilization protocols","Treatment plans explained clearly, with no surprises"])}</ul><p><a class="btn" href="about.html">Know more {ic(I["arrow"])}</a></p></div></div></section>
<section><div class="wrap"><div class="stats rv"><div><b data-n="5000" data-s="+">0</b><span>Happy patients</span></div><div><b data-n="10" data-s="+">0</b><span>Years of experience</span></div><div><b data-n="15" data-s="+">0</b><span>Treatments offered</span></div><div><b data-n="98" data-s="%">0</b><span>Patient satisfaction</span></div></div></div></section>
<section class="soft"><div class="wrap">{hd("Why Choose Us","Dental care you can feel good about")}<div class="grid g4">{"".join(f'<div class="card ibox rv"><div class="ib">{ic(I[a])}</div><h3>{b}</h3><p>{c}</p></div>' for a,b,c in why)}</div></div></section>
<section><div class="wrap">{hd("How it works","Four simple steps to a better smile")}<div class="grid g4 steps">{"".join(f'<div class="card step rv"><h3>{a}</h3><p>{b}</p></div>' for a,b in steps)}</div></div></section>
<section class="soft"><div class="wrap">{hd("Dental Cases","Real results, real smiles")}<div class="grid g3">{"".join(f'<div class="card rv"><div class="ba">{ph("Before")}{ph("After")}</div><div class="bd"><h3>{n}</h3></div></div>' for n in ["Smile makeover","Aligner correction","Implant restoration"])}</div><p style="text-align:center;margin-top:2rem"><a class="btn o" href="dental-cases.html">See all cases {ic(I["arrow"])}</a></p></div></section>
<section><div class="wrap">{hd("Testimonials","What our patients say")}<div class="grid g3">{"".join(f'<div class="card rev rv"><div class="stars">{ic(I["star"])*5}</div><p>“{t}”</p><div class="who"><span class="av">{n[0]}</span>{n}</div></div>' for n,t in revs)}</div></div></section>
<section class="soft"><div class="wrap" style="max-width:820px">{hd("FAQs","Common questions")}<div class="faq rv">{"".join(f'<details><summary>{q}{ic(I["plus"])}</summary><p>{a}</p></details>' for q,a in faq)}</div></div></section>{cta()}'''
write("index.html",h+foot())

# ABOUT
h=head("about.html","About | Wing's Dental Care","Meet the team and learn about our approach to dental care.")
h+=f'''<section class="pg"><div class="wrap"><p class="eyebrow">About us</p><h1>Dentistry that puts you first</h1><p>Skilled hands, modern technology and a warm, honest approach.</p></div></section>
<section><div class="wrap split"><div class="rv">{ph("Doctor portrait")}</div><div class="rv"><h2>Meet your dental surgeon</h2><p>Our lead surgeon holds a BDS and is an ex senior resident, bringing hospital-level experience to a personal, friendly clinic. Replace this text with the doctor's real profile.</p><ul class="chk">{"".join(f'<li>{ic(I["check"])}{t}</li>' for t in ["BDS qualified","Ex senior resident","Special interest in implants and cosmetic dentistry"])}</ul></div></div></section>
<section class="soft"><div class="wrap">{hd("Our Values","What we stand for")}<div class="grid g3">{"".join(f'<div class="card ibox rv"><div class="ib">{ic(I[a])}</div><h3>{b}</h3><p>{c}</p></div>' for a,b,c in [("heart","Patient first","Every plan is designed around your comfort and goals."),("shield","Safety","Strict infection control on every visit."),("spark","Excellence","Modern techniques and continuous learning.")])}</div></div></section>
<section><div class="wrap">{hd("Our Clinic","A calm, modern space")}<div class="grid g3">{"".join(f'<div class="rv">{ph("Clinic photo")}</div>' for _ in range(3))}</div></div></section>{cta()}'''
write("about.html",h+foot())

# TREATMENTS
h=head("treatments.html","Treatments | Wing's Dental Care","Explore our full range of dental treatments.")
h+=f'''<section class="pg"><div class="wrap"><p class="eyebrow">Treatments</p><h1>Comprehensive Dental Solutions</h1><p>From routine care to advanced procedures, under one roof.</p></div></section><section><div class="wrap">'''
for i,s in enumerate(S):
    h+=f'<div class="tr" id="t{i}"><div class="rv">{ph(s[0])}</div><div class="rv"><div class="ibox" style="padding:0"><div class="ib">{ic(I[s[1]])}</div></div><h2>{s[0]}</h2><p>{s[2]} Replace with detailed treatment information.</p><a class="btn" href="contact.html">{ic(I["cal"])}Book Appointment</a></div></div>'
h+=f'</div></section>{cta()}'
write("treatments.html",h+foot())

# CASES
h=head("dental-cases.html","Dental Cases | Wing's Dental Care","Before and after results from our patients.")
h+=f'''<section class="pg"><div class="wrap"><p class="eyebrow">Dental Cases</p><h1>Real results, real smiles</h1><p>Browse treatments completed at our clinic.</p></div></section><section><div class="wrap"><div class="chips"><button class="chip on" data-f="all">All</button><button class="chip" data-f="gen">General</button><button class="chip" data-f="cos">Cosmetic</button><button class="chip" data-f="adv">Advanced</button></div><div class="grid g3">'''
for i in range(9):
    s=S[i%len(S)];h+=f'<div class="card rv" data-cat="{s[3]}"><div class="ba">{ph("Before")}{ph("After")}</div><div class="bd"><h3>{s[0]}</h3><p>Case description placeholder.</p></div></div>'
h+=f'</div></div></section>{cta()}'
write("dental-cases.html",h+foot())

# CONTACT
h=head("contact.html","Contact | Wing's Dental Care","Book an appointment or reach us on WhatsApp.")
opts="".join(f"<option>{s[0]}</option>" for s in S)
h+=f'''<section class="pg"><div class="wrap"><p class="eyebrow">Contact</p><h1>Book your appointment</h1><p>Fill the form and it opens WhatsApp with your details ready to send.</p></div></section>
<section><div class="wrap split" style="align-items:start"><div class="rv"><form id="wa-form"><div class="two"><label>Name<input name="name" required autocomplete="name"></label><label>Phone<input name="phone" type="tel" required autocomplete="tel"></label></div><div class="two"><label>Treatment<select name="service">{opts}</select></label><label>Preferred date<input name="date" type="date"></label></div><label>Message<textarea name="msg" rows="4"></textarea></label><button class="btn wa" type="submit">{WA.replace("<svg","<svg class='ic' style='fill:currentColor;stroke:none'")}Send on WhatsApp</button></form></div>
<div class="rv"><ul class="cl"><li><span class="ib">{ic(I["pin"])}</span><div><b>Address</b><span>Your clinic address, City, State</span></div></li><li><span class="ib">{ic(I["phone"])}</span><div><b>Phone</b><span>+91 99999 99999</span></div></li><li><span class="ib">{ic(I["mail"])}</span><div><b>Email</b><span>hello@example.com</span></div></li><li><span class="ib">{ic(I["clock"])}</span><div><b>Hours</b><span>Mon–Sat, 10 am – 8 pm</span></div></li></ul><div class="ph map" role="img" aria-label="Map placeholder">{ic(I["pin"])}<small>Google Map embed placeholder</small></div></div></div></section>'''
write("contact.html",h+foot())
