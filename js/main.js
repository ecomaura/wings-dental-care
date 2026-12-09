const WA_NUMBER="919999999999"; // TODO: replace with clinic WhatsApp number (country code + number, no +)
const WA_MSG="Hello Wing's Dental Care, I would like to book an appointment.";
const waLink=m=>`https://wa.me/${WA_NUMBER}?text=${encodeURIComponent(m||WA_MSG)}`;
document.querySelectorAll("[data-wa]").forEach(a=>{a.href=waLink();a.target="_blank";a.rel="noopener"});
const hd=document.querySelector("header"),bg=document.querySelector(".burger"),nv=document.querySelector(".links");
addEventListener("scroll",()=>hd.classList.toggle("s",scrollY>10),{passive:true});
bg.addEventListener("click",()=>{const o=nv.classList.toggle("open");bg.classList.toggle("x",o);bg.setAttribute("aria-expanded",o);document.body.style.overflow=o?"hidden":""});
nv.querySelectorAll("a").forEach(a=>a.addEventListener("click",()=>{nv.classList.remove("open");bg.classList.remove("x");document.body.style.overflow=""}));
const io=new IntersectionObserver(e=>e.forEach(x=>{if(x.isIntersecting){x.target.classList.add("in");io.unobserve(x.target)}}),{threshold:.12});
document.querySelectorAll(".rv").forEach((el,i)=>{el.style.setProperty("--d",(i%4)*.08+"s");io.observe(el)});
const co=new IntersectionObserver(e=>e.forEach(x=>{if(!x.isIntersecting)return;const el=x.target,t=+el.dataset.n,s=el.dataset.s||"";let st;const f=ts=>{st=st||ts;const p=Math.min((ts-st)/1600,1);el.textContent=Math.floor(t*(1-Math.pow(1-p,3)))+s;p<1&&requestAnimationFrame(f)};requestAnimationFrame(f);co.unobserve(el)}),{threshold:.5});
document.querySelectorAll("[data-n]").forEach(el=>co.observe(el));
document.querySelectorAll(".chip").forEach(c=>c.addEventListener("click",()=>{document.querySelectorAll(".chip").forEach(x=>x.classList.remove("on"));c.classList.add("on");document.querySelectorAll("[data-cat]").forEach(k=>k.classList.toggle("hide",c.dataset.f!=="all"&&k.dataset.cat!==c.dataset.f))}));
const fm=document.getElementById("wa-form");
if(fm)fm.addEventListener("submit",e=>{e.preventDefault();const d=new FormData(fm);const m=`New appointment request\nName: ${d.get("name")}\nPhone: ${d.get("phone")}\nTreatment: ${d.get("service")}\nPreferred date: ${d.get("date")||"-"}\nMessage: ${d.get("msg")||"-"}`;open(waLink(m),"_blank","noopener")});
document.querySelectorAll(".yr").forEach(y=>y.textContent=new Date().getFullYear());
