(function(){
  "use strict";
  var C = window.CONFIG || {};
  var LG=(document.documentElement.lang||"it")==="en"?"en":"it";
  function get(k){var v=C;k.split(".").forEach(function(p){v=(v&&v[p]!==undefined)?v[p]:""});
    if(v&&typeof v==="object")v=v[LG]||v.it||"";return v}
  function filled(v){return v!==undefined&&v!==null&&String(v).trim()!==""}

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

  // Tabella tempi ospedali (config.HOSPITAL_DISTANCES = array)
  var HD=C.HOSPITAL_DISTANCES;
  if(Array.isArray(HD)&&HD.length){
    var pick=function(v){return v&&typeof v==="object"?(v[LG]||v.it||""):(v||"")};
    var H=LG==="en"?["Hospital","On foot","By car"]:["Ospedale","A piedi","In auto"];
    document.querySelectorAll("[data-hosp]").forEach(function(box){
      var tb=document.createElement("table");tb.className="hosp";
      var cp=document.createElement("caption");cp.textContent=LG==="en"?"Hospitals in the area: approximate times":"Ospedali in zona: tempi indicativi";tb.appendChild(cp);
      var tr=document.createElement("tr");H.forEach(function(h){var th=document.createElement("th");th.scope="col";th.textContent=h;tr.appendChild(th)});
      var hd=document.createElement("thead");hd.appendChild(tr);tb.appendChild(hd);
      var bd=document.createElement("tbody");
      HD.forEach(function(r){var tr=document.createElement("tr");
        var th=document.createElement("th");th.scope="row";th.textContent=r.name;tr.appendChild(th);
        [pick(r.walk),pick(r.car)].forEach(function(v){var td=document.createElement("td");td.textContent=v;tr.appendChild(td)});
        bd.appendChild(tr)});
      tb.appendChild(bd);box.querySelector(".hosp-table").appendChild(tb);box.hidden=false;
    });
  }

  // Menu mobile
  var mb=document.querySelector(".menu-btn"), ul=document.querySelector(".nav ul");
  if(mb&&ul){
    mb.addEventListener("click",function(){var o=ul.classList.toggle("open");mb.setAttribute("aria-expanded",o)});
    ul.addEventListener("click",function(e){if(e.target.tagName==="A"){ul.classList.remove("open");mb.setAttribute("aria-expanded","false")}});
  }

  // Lightbox accessibile (tastiera + swipe)
  var links=[].slice.call(document.querySelectorAll("a[data-lightbox]"));
  if(!links.length) return;
  var it=(document.documentElement.lang||"it")==="it";
  var L={close:it?"Chiudi":"Close",prev:it?"Foto precedente":"Previous photo",next:it?"Foto successiva":"Next photo",gal:it?"Galleria fotografica":"Photo gallery"};
  var lb=document.createElement("div");
  lb.className="lb";lb.setAttribute("role","dialog");lb.setAttribute("aria-modal","true");lb.setAttribute("aria-label",L.gal);
  lb.innerHTML='<button class="x" type="button" aria-label="'+L.close+'">&times;</button><button class="p" type="button" aria-label="'+L.prev+'">&#8249;</button><figure style="margin:0;display:flex;flex-direction:column;align-items:center"><img alt=""><figcaption aria-live="polite"></figcaption></figure><button class="n" type="button" aria-label="'+L.next+'">&#8250;</button>';
  document.body.appendChild(lb);
  var img=lb.querySelector("img"), cap=lb.querySelector("figcaption"), cur=0, opener=null;
  function show(i){
    cur=(i+links.length)%links.length;
    var a=links[cur], th=a.querySelector("img");
    img.src=a.href;img.alt=th?th.alt:"";
    cap.textContent=(th?th.alt.replace(/\s*\(\d+\/\d+\)$/,""):"")+" ("+(cur+1)+"/"+links.length+")";
    var nx=links[(cur+1)%links.length];(new Image()).src=nx.href;
  }
  function open(i,from){opener=from;show(i);lb.classList.add("on");document.body.style.overflow="hidden";lb.querySelector(".x").focus()}
  function close(){lb.classList.remove("on");document.body.style.overflow="";if(opener)opener.focus()}
  links.forEach(function(a,i){a.addEventListener("click",function(e){e.preventDefault();open(i,a)})});
  lb.querySelector(".x").addEventListener("click",close);
  lb.querySelector(".p").addEventListener("click",function(){show(cur-1)});
  lb.querySelector(".n").addEventListener("click",function(){show(cur+1)});
  lb.addEventListener("click",function(e){if(e.target===lb)close()});
  document.addEventListener("keydown",function(e){
    if(!lb.classList.contains("on"))return;
    if(e.key==="Escape")close();
    else if(e.key==="ArrowLeft")show(cur-1);
    else if(e.key==="ArrowRight")show(cur+1);
    else if(e.key==="Tab"){ // focus trap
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
