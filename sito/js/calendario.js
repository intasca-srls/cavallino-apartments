/* Calendario di prenotazione: scelta di arrivo e partenza con due tocchi.
   Scrive nei campi b-dal / b-al (nascosti); si apre dal pulsante b-date e si chiude scelta la partenza.
   Con CONFIG.API_BASE legge i giorni occupati: GET {API_BASE}/calendario?alloggio=&dal=&al= -> {occupati:["AAAA-MM-GG",...]} */
(function(){
  "use strict";
  var host=document.getElementById("b-cal"), dal=document.getElementById("b-dal"), al=document.getElementById("b-al"),
      apt=document.getElementById("b-alloggio"), btn=document.getElementById("b-date"), val=document.getElementById("b-date-v");
  if(!host||!dal||!al||!btn||!host.showModal) return;
  var empty=val.textContent, anc=btn;   // anc = il campo da cui si è aperto (barra o riquadro a destra)
  var side=[].slice.call(document.querySelectorAll("[data-caldate]"));
  var C=window.CONFIG||{}, api=(C.API_BASE||"").replace(/\/+$/,"");
  var it=(document.documentElement.lang||"it")==="it", loc=it?"it-IT":"en-GB";
  var L=it?{prev:"Mese precedente",next:"Mese successivo",pickIn:"Scegli il giorno di arrivo",pickOut:"Ora scegli il giorno di partenza",
      night:"notte",nights:"notti",close:"Chiudi",clear:"Cancella le date",busy:"occupato",inS:"arrivo",outS:"partenza",free:"Libero",taken:"Occupato",sel:"Le tue date"}
    :{prev:"Previous month",next:"Next month",pickIn:"Choose your check-in day",pickOut:"Now choose your check-out day",
      night:"night",nights:"nights",close:"Close",clear:"Clear dates",busy:"booked",inS:"check-in",outS:"check-out",free:"Available",taken:"Booked",sel:"Your dates"};
  var pad=function(n){return String(n).padStart(2,"0")},
      iso=function(d){return d.getFullYear()+"-"+pad(d.getMonth()+1)+"-"+pad(d.getDate())},
      parse=function(s){return s?new Date(s+"T12:00:00"):null},
      add=function(d,n){var x=new Date(d);x.setDate(x.getDate()+n);return x};
  var today=iso(new Date()), busy={}, view=new Date(), focusIso=null;
  view.setDate(1);
  var wide=window.matchMedia("(min-width:700px)");

  host.innerHTML='<div class="cal-head"><button type="button" class="cal-nav" data-d="-1" aria-label="'+L.prev+'">&#8249;</button>'+
    '<p class="cal-hint" id="b-cal-h" aria-live="polite"></p><button type="button" class="cal-nav" data-d="1" aria-label="'+L.next+'">&#8250;</button></div>'+
    '<div class="cal-months"></div><div class="cal-foot">'+
    (api?'<span class="cal-key"><i class="k-busy"></i>'+L.taken+'</span>':'')+
    '<button type="button" class="cal-clear" hidden>'+L.clear+'</button><button type="button" class="cal-close">'+L.close+'</button></div>';
  var months=host.querySelector(".cal-months"), hint=host.querySelector(".cal-hint"), clr=host.querySelector(".cal-clear");

  function nightsFree(a,b){for(var d=parse(a);iso(d)<b;d=add(d,1)){if(busy[iso(d)])return false}return true}
  function set(a,b){
    dal.value=a||"";al.value=b||"";
    [dal,al].forEach(function(e){e.dispatchEvent(new Event("change",{bubbles:true}))});
    draw();
  }
  function pick(s){
    var a=dal.value,b=al.value;
    if(!a||b||s<=a){ if(busy[s])return; focusIso=s; set(s,""); return }
    if(!nightsFree(a,s)){ if(!busy[s]){focusIso=s;set(s,"")} return }
    focusIso=s; set(a,s); setTimeout(shut,280);
  }
  function label(d){return d.toLocaleDateString(loc,{weekday:"long",day:"numeric",month:"long",year:"numeric"})}
  function month(first){
    var y=first.getFullYear(),m=first.getMonth(),a=dal.value,b=al.value;
    var h='<div class="cal-m"><p class="cal-title">'+first.toLocaleDateString(loc,{month:"long",year:"numeric"})+'</p><table role="grid"><thead><tr>';
    for(var i=0;i<7;i++){var wd=add(new Date(2024,0,1),i);h+='<th scope="col" abbr="'+wd.toLocaleDateString(loc,{weekday:"long"})+'">'+wd.toLocaleDateString(loc,{weekday:"narrow"})+'</th>'}
    h+='</tr></thead><tbody><tr>';
    var lead=(first.getDay()+6)%7, days=new Date(y,m+1,0).getDate(), cell=0;
    for(i=0;i<lead;i++,cell++)h+='<td></td>';
    for(var n=1;n<=days;n++,cell++){
      if(cell&&cell%7===0)h+='</tr><tr>';
      var d=new Date(y,m,n,12), s=iso(d), past=s<today, isBusy=!!busy[s];
      var cls=["cal-d"], extra="";
      if(s===a)cls.push(b?"is-in":"is-solo"); if(s===b)cls.push("is-out");
      if(a&&b&&s>a&&s<b)cls.push("in-range");
      if(s===today)cls.push("is-today");
      if(isBusy)cls.push("is-busy");
      if(s===a)extra=", "+L.inS; else if(s===b)extra=", "+L.outS; else if(isBusy)extra=", "+L.busy;
      // il giorno occupato resta sceglibile come partenza (si esce la mattina)
      var dis=past||(isBusy&&!(a&&!b&&s>a&&nightsFree(a,s)));
      h+='<td><button type="button" class="'+cls.join(" ")+'" data-iso="'+s+'" tabindex="-1"'+(dis?' disabled':'')+
         ' aria-pressed="'+(s===a||s===b)+'" aria-label="'+label(d)+extra+'">'+n+'</button></td>';
    }
    while(cell%7){h+='<td></td>';cell++}
    return h+'</tr></tbody></table></div>';
  }
  function hintShort(a,b){
    var f={day:"numeric",month:"short"}, x=parse(a).toLocaleDateString(loc,f);
    if(!b)return x+" – …";
    var k=Math.round((parse(b)-parse(a))/864e5);
    return x+" – "+parse(b).toLocaleDateString(loc,f)+" · "+k+" "+(k===1?L.night:L.nights);
  }
  // A comparsa: sotto (o sopra) il campo su schermi larghi, dal basso sul telefono (posizione in CSS)
  function place(){
    host.style.top=host.style.left="";
    if(!wide.matches)return;
    var r=anc.getBoundingClientRect(), w=host.offsetWidth, h=host.offsetHeight, vw=document.documentElement.clientWidth, vh=window.innerHeight, gap=10;
    var top=r.bottom+gap;
    if(anc!==btn&&r.left-w-gap>=gap){ // riquadro a destra: il calendario si apre di fianco, senza coprirlo
      host.style.top=(Math.max(gap,Math.min(r.top,vh-h-gap))+window.scrollY)+"px";host.style.left=(r.left-w-gap)+"px";return;
    }
    // se sotto non c'è posto la pagina sale quanto basta: il campo resta visibile sopra il calendario
    var over=top+h+gap-vh; if(over>0){window.scrollBy({top:over,behavior:"instant"});r=anc.getBoundingClientRect();top=r.bottom+gap}
    top=Math.max(gap,Math.min(top,vh-h-gap));
    host.style.top=(top+window.scrollY)+"px";
    host.style.left=Math.max(gap,Math.min(r.left+r.width/2-w/2,vw-w-gap))+"px";
  }
  function open(e){
    if(host.open)return;
    anc=e&&side.indexOf(e.currentTarget)>-1?e.currentTarget:btn;
    var d=parse(dal.value); if(d)view=new Date(d.getFullYear(),d.getMonth(),1);
    draw();
    var y=window.scrollY; host.showModal(); window.scrollTo({top:y,behavior:"instant"}); // l'apertura non deve spostare la pagina
    place(); anc.setAttribute("aria-expanded","true");
    var t=months.querySelector('.cal-d[tabindex="0"]'); if(t)t.focus({preventScroll:true});
  }
  function shut(){if(host.open)host.close()}
  btn.addEventListener("click",open);
  side.forEach(function(b){b.addEventListener("click",open)});
  host.addEventListener("close",function(){anc.setAttribute("aria-expanded","false");anc.focus({preventScroll:true})});
  window.addEventListener("resize",function(){if(host.open)place()});
  function draw(){
    var n=wide.matches?2:1, h="";
    for(var i=0;i<n;i++)h+=month(new Date(view.getFullYear(),view.getMonth()+i,1));
    months.innerHTML=h;
    var a=dal.value,b=al.value;
    if(a&&b){var k=Math.round((parse(b)-parse(a))/864e5),f={day:"numeric",month:"short"};
      hint.textContent=parse(a).toLocaleDateString(loc,f)+" – "+parse(b).toLocaleDateString(loc,f)+" · "+k+" "+(k===1?L.night:L.nights)}
    else hint.textContent=a?L.pickOut:L.pickIn;
    clr.hidden=!a;
    val.textContent=a?hintShort(a,b):empty; btn.classList.toggle("has",!!a);
    side.forEach(function(b){b.querySelector("[data-datev]").textContent=val.textContent;b.classList.toggle("has",!!a)});
    var prev=host.querySelector('.cal-nav[data-d="-1"]'), cur=new Date();cur.setDate(1);
    prev.disabled=view.getFullYear()===cur.getFullYear()&&view.getMonth()===cur.getMonth();
    // un solo elemento nel giro del tab: il giorno attivo
    var t=(focusIso&&months.querySelector('[data-iso="'+focusIso+'"]:not([disabled])'))||months.querySelector(".cal-d.is-in:not([disabled])")||
          months.querySelector('[data-iso="'+today+'"]:not([disabled])')||months.querySelector(".cal-d:not([disabled])");
    if(t)t.tabIndex=0;
  }
  function load(){
    if(!api||!apt)return;
    var from=iso(new Date(view.getFullYear(),view.getMonth(),1,12)), to=iso(new Date(view.getFullYear(),view.getMonth()+3,0,12));
    fetch(api+"/calendario?alloggio="+encodeURIComponent(apt.value)+"&dal="+from+"&al="+to,{headers:{Accept:"application/json"}})
      .then(function(r){if(!r.ok)throw 0;return r.json()})
      .then(function(j){(j&&j.occupati||[]).forEach(function(s){if(/^\d{4}-\d{2}-\d{2}$/.test(s))busy[s]=1});draw()})
      .catch(function(){});
  }
  function go(dm){view=new Date(view.getFullYear(),view.getMonth()+dm,1);draw();if(host.open)place();load()}

  host.addEventListener("click",function(e){
    if(e.target===host){var q=host.getBoundingClientRect();if(e.clientX<q.left||e.clientX>q.right||e.clientY<q.top||e.clientY>q.bottom)shut();return}
    var b=e.target.closest("button");if(!b||b.disabled)return;
    if(b.className==="cal-close"){shut();return}
    if(b.dataset.iso)pick(b.dataset.iso);
    else if(b.dataset.d)go(+b.dataset.d);
    else if(b===clr){focusIso=null;set("","")}
    if(b.dataset.iso){var f=months.querySelector('[data-iso="'+b.dataset.iso+'"]');if(f)f.focus()}
  });
  months.addEventListener("keydown",function(e){
    var b=e.target.closest(".cal-d");if(!b)return;
    var step={ArrowLeft:-1,ArrowRight:1,ArrowUp:-7,ArrowDown:7}[e.key];if(!step)return;
    e.preventDefault();
    var s=iso(add(parse(b.dataset.iso),step));if(s<today)return;
    focusIso=s;
    var shown=months.querySelector('[data-iso="'+s+'"]');
    if(!shown){go(step>0?1:-1)}else draw();
    var f=months.querySelector('[data-iso="'+s+'"]');if(f)f.focus();
  });
  if(apt)apt.addEventListener("change",function(){busy={};draw();load()});
  (wide.addEventListener?wide.addEventListener("change",function(){draw();if(host.open)place()}):wide.addListener(draw));
  document.addEventListener("date-impostate",draw);
  draw();load();
})();
