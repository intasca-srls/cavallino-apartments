(function(){
  "use strict";
  var C = window.CONFIG || {};
  var LG=(document.documentElement.lang||"it")==="en"?"en":"it";
  function get(k){var v=C;k.split(".").forEach(function(p){v=(v&&v[p]!==undefined)?v[p]:""});
    if(v&&typeof v==="object")v=v[LG]||v.it||"";return v}
  function filled(v){return v!==undefined&&v!==null&&String(v).trim()!==""}
  function svg(id,cls){var s=document.createElementNS("http://www.w3.org/2000/svg","svg");s.setAttribute("class","ico "+(cls||""));
    s.setAttribute("aria-hidden","true");s.setAttribute("focusable","false");
    var u=document.createElementNS("http://www.w3.org/2000/svg","use");u.setAttribute("href","#i-"+id);s.appendChild(u);return s}

  // Render dei valori di configurazione: vuoto = nascosto
  document.querySelectorAll("[data-cfg],[data-if]").forEach(function(el){
    var key=el.getAttribute("data-cfg")||el.getAttribute("data-if");
    var keys=key.split("|"), val="";
    keys.some(function(k){val=get(k);return filled(val)});
    if(!filled(val)){el.hidden=true;return}
    if(el.hasAttribute("data-cfg")){
      var tpl=el.getAttribute("data-tpl"), s=String(val).trim();
      var hr=el.getAttribute("data-href");
      if(hr){el.setAttribute("href",hr.replace("{v}",hr.indexOf("wa.me")>-1||hr.indexOf("tel:")===0?s.replace(/[^\d+]/g,""):s))}
      if(!el.hasAttribute("data-nottext")) el.textContent=tpl?tpl.replace("{v}",s):s;
    }
    el.hidden=false;
  });

  // data-unless: il contrario di data-if, si vede solo se tutti i valori sono vuoti
  document.querySelectorAll("[data-unless]").forEach(function(el){
    el.hidden=el.getAttribute("data-unless").split("|").some(function(k){return filled(get(k))});
  });

  // Telefono: delle schede "Come muoversi" resta aperta solo la prima
  if(window.matchMedia("(max-width:699px)").matches)
    document.querySelectorAll(".move-card ~ .move-card").forEach(function(d){d.open=false});

  // Tabella tempi ospedali (config.HOSPITAL_DISTANCES = array)
  var HD=C.HOSPITAL_DISTANCES;
  if(Array.isArray(HD)&&HD.length){
    var pick=function(v){return v&&typeof v==="object"?(v[LG]||v.it||""):(v||"")};
    var H=LG==="en"?[["","Hospital"],["walk","On foot"],["car","By car"]]:[["","Ospedale"],["walk","A piedi"],["car","In auto"]];
    document.querySelectorAll("[data-hosp]").forEach(function(box){
      var tb=document.createElement("table");tb.className="hosp";
      var cp=document.createElement("caption");cp.textContent=LG==="en"?"Hospitals in the area: approximate times":"Ospedali in zona: tempi indicativi";tb.appendChild(cp);
      var tr=document.createElement("tr");H.forEach(function(h){var th=document.createElement("th");th.scope="col";
        if(h[0])th.appendChild(svg(h[0]));th.appendChild(document.createTextNode(h[1]));tr.appendChild(th)});
      var hd=document.createElement("thead");hd.appendChild(tr);tb.appendChild(hd);
      var bd=document.createElement("tbody");
      HD.forEach(function(r){var tr=document.createElement("tr");
        var th=document.createElement("th");th.scope="row";th.appendChild(svg("cross"));th.appendChild(document.createTextNode(r.name));tr.appendChild(th);
        [pick(r.walk),pick(r.car)].forEach(function(v){var td=document.createElement("td");td.textContent=v;tr.appendChild(td)});
        bd.appendChild(tr)});
      tb.appendChild(bd);box.querySelector(".hosp-table").appendChild(tb);box.hidden=false;
    });
  }

  // Menu mobile accessibile: Escape, focus trap, chiusura al click fuori
  var mb=document.querySelector(".menu-btn"), ul=document.getElementById("menu");
  if(mb&&ul){
    var mq=window.matchMedia("(max-width:940px)");
    function setMenu(o,back){ul.classList.toggle("open",o);mb.setAttribute("aria-expanded",o?"true":"false");
      if(o){var f=ul.querySelector("a:not([hidden])");if(f)f.focus()}else if(back)mb.focus()}
    mb.addEventListener("click",function(){setMenu(!ul.classList.contains("open"))});
    ul.addEventListener("click",function(e){if(e.target.closest("a"))setMenu(false)});
    document.addEventListener("click",function(e){if(ul.classList.contains("open")&&!e.target.closest(".nav"))setMenu(false)});
    document.addEventListener("keydown",function(e){
      if(!ul.classList.contains("open")||!mq.matches)return;
      if(e.key==="Escape"){setMenu(false,true);return}
      if(e.key==="Tab"){
        var f=[].slice.call(ul.querySelectorAll("a")).filter(function(a){return a.offsetParent!==null});f.unshift(mb);
        var i=f.indexOf(document.activeElement),n=f.length;
        if(e.shiftKey&&(i<=0)){e.preventDefault();f[n-1].focus()}
        else if(!e.shiftKey&&(i===n-1)){e.preventDefault();f[0].focus()}
      }
    });
    var onq=function(){if(!mq.matches)setMenu(false)};
    if(mq.addEventListener)mq.addEventListener("change",onq);
  }

  // Voce di menu attiva sulla home (sezione in vista)
  if("IntersectionObserver" in window){
    var navA=[].slice.call(document.querySelectorAll('.nav ul a[href*="#"]')), map={};
    navA.forEach(function(a){var h=a.getAttribute("href"),i=h.indexOf("#");if(i>-1&&(i===0||h.indexOf("index.html")===0)&&!a.classList.contains("btn"))map[h.slice(i+1)]=a});
    var secs=Object.keys(map).map(function(id){return document.getElementById(id)}).filter(Boolean);
    if(secs.length&&document.getElementById("appartamenti")){
      var io=new IntersectionObserver(function(es){es.forEach(function(en){
        if(!en.isIntersecting){map[en.target.id].removeAttribute("aria-current");return}
        {Object.keys(map).forEach(function(k){map[k].removeAttribute("aria-current")});map[en.target.id].setAttribute("aria-current","true")}})},
        {rootMargin:"-30% 0px -60% 0px"});
      secs.forEach(function(s){io.observe(s)});
    }
  }

  // Lightbox accessibile (tastiera + swipe + contatore + precaricamento)
  var links=[].slice.call(document.querySelectorAll("a[data-lightbox]"));
  if(!links.length) return;
  var it=LG==="it";
  var L={close:it?"Chiudi":"Close",prev:it?"Foto precedente":"Previous photo",next:it?"Foto successiva":"Next photo",gal:it?"Galleria fotografica":"Photo gallery"};
  var lb=document.createElement("div");
  lb.className="lb";lb.setAttribute("role","dialog");lb.setAttribute("aria-modal","true");lb.setAttribute("aria-label",L.gal);
  lb.innerHTML='<span class="cnt" aria-live="polite"></span><button class="x" type="button" aria-label="'+L.close+'"></button><button class="p" type="button" aria-label="'+L.prev+'"></button><figure><img alt=""><figcaption></figcaption></figure><button class="n" type="button" aria-label="'+L.next+'"></button>';
  lb.querySelector(".x").appendChild(svg("close"));lb.querySelector(".p").appendChild(svg("chev-l"));lb.querySelector(".n").appendChild(svg("chev-r"));
  document.body.appendChild(lb);
  var img=lb.querySelector("img"), cap=lb.querySelector("figcaption"), cnt=lb.querySelector(".cnt"), cur=0, opener=null;
  function pre(i){var a=links[(i+links.length)%links.length];(new Image()).src=a.href}
  function show(i){
    cur=(i+links.length)%links.length;
    var a=links[cur], th=a.querySelector("img");
    img.src=a.href;img.alt=th?th.alt:"";
    cap.textContent=th?th.alt:"";cnt.textContent=(cur+1)+" / "+links.length;
    pre(cur+1);pre(cur-1);
  }
  function open(i,from){opener=from||document.activeElement;show(i);lb.classList.add("on");document.body.style.overflow="hidden";lb.querySelector(".x").focus()}
  function close(){lb.classList.remove("on");document.body.style.overflow="";if(opener&&opener.focus)opener.focus()}
  links.forEach(function(a,i){a.addEventListener("click",function(e){e.preventDefault();open(i,a)})});
  // Miniature del mosaico e "Mostra tutte le foto": aprono la stessa galleria
  document.querySelectorAll("[data-lbopen]").forEach(function(el){
    el.addEventListener("click",function(e){
      e.preventDefault();var h=el.getAttribute("href"),i=0;
      if(h){links.forEach(function(a,k){if(a.getAttribute("href")===h)i=k})}
      open(i,el);
    });
  });
  lb.querySelector(".x").addEventListener("click",close);
  lb.querySelector(".p").addEventListener("click",function(){show(cur-1)});
  lb.querySelector(".n").addEventListener("click",function(){show(cur+1)});
  lb.addEventListener("click",function(e){if(e.target===lb)close()});
  document.addEventListener("keydown",function(e){
    if(!lb.classList.contains("on"))return;
    if(e.key==="Escape")close();
    else if(e.key==="ArrowLeft")show(cur-1);
    else if(e.key==="ArrowRight")show(cur+1);
    else if(e.key==="Tab"){
      var f=[].slice.call(lb.querySelectorAll("button")),first=f[0],last=f[f.length-1];
      if(e.shiftKey&&document.activeElement===first){e.preventDefault();last.focus()}
      else if(!e.shiftKey&&document.activeElement===last){e.preventDefault();first.focus()}
    }
  });
  var sx=null;
  lb.addEventListener("touchstart",function(e){sx=e.changedTouches[0].clientX},{passive:true});
  lb.addEventListener("touchend",function(e){
    if(sx===null)return;var d=e.changedTouches[0].clientX-sx;sx=null;
    if(Math.abs(d)>45)show(cur+(d<0?1:-1));
  },{passive:true});
})();
