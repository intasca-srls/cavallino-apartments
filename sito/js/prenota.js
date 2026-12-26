(function(){
  "use strict";
  var C=window.CONFIG||{}, box=document.getElementById("prenota");
  var lang=(document.documentElement.lang||"it")==="it"?"it":"en";
  var T={
    it:{bilocale:"Il Bilocale",trilocale:"Il Trilocale",
      dates:"Controlla le date: l'uscita deve essere dopo l'arrivo e l'arrivo non può essere nel passato.",
      guests:"Indica il numero di ospiti.",maxg:"Per questo alloggio il massimo è di {n} ospiti.",name:"Inserisci il tuo nome.",
      mail:"Inserisci un indirizzo email valido.",checking:"Verifico la disponibilità…",
      ok:"Disponibile per queste date. Totale: {t}.",ko:"Non disponibile per queste date. Prova con altre date o l'altro appartamento.",
      err:"Al momento non riesco a completare l'operazione. Riprova tra poco.",going:"Ti porto al pagamento sicuro…",
      sub:"Richiesta di disponibilità – {a}",
      body:"Buongiorno,\nvorrei informazioni su: {a}\nArrivo: {d}\nPartenza: {p}\nOspiti: {g}\nNome: {n}\nTelefono: {t}\nEmail: {e}\n\n{m}\n"},
    en:{bilocale:"The One-Bedroom",trilocale:"The Large Apartment",
      dates:"Please check your dates: check-out must be after check-in, and check-in cannot be in the past.",
      guests:"Please enter the number of guests.",maxg:"The maximum for this apartment is {n} guests.",name:"Please enter your name.",
      mail:"Please enter a valid email address.",checking:"Checking availability…",
      ok:"Available for these dates. Total: {t}.",ko:"Not available for these dates. Try different dates or the other apartment.",
      err:"We could not complete the request right now. Please try again shortly.",going:"Taking you to secure payment…",
      sub:"Availability request – {a}",
      body:"Hello,\nI would like information about: {a}\nCheck-in: {d}\nCheck-out: {p}\nGuests: {g}\nName: {n}\nPhone: {t}\nEmail: {e}\n\n{m}\n"}
  }[lang];
  var api=(C.API_BASE||"").replace(/\/+$/,"");
  var hasMail=!!(C.EMAIL&&C.EMAIL.trim()), waNum=(C.WHATSAPP||"").replace(/\D/g,""), hasWa=!!waNum;
  if(!box) return;
  box.hidden=false;
  // Ospiti con − e +
  box.querySelector(".step").addEventListener("click",function(e){
    var b=e.target.closest("[data-step]"),i=document.getElementById("b-ospiti");if(!b)return;
    var n=(parseInt(i.value,10)||1)+(+b.dataset.step),mx=parseInt(i.max,10)||99;
    i.value=Math.max(1,Math.min(mx,n));i.dispatchEvent(new Event("change",{bubbles:true}));
  });
  // Ospiti massimi dell'appartamento scelto (valgono anche senza canale); se si cambia casa il numero scende al massimo
  var f=box.querySelector("form"), $=function(n){return f.elements[n]};
  function maxFor(){var m=(C.MAX_GUESTS||{})[$("alloggio").value];return m?parseInt(m,10):0}
  function syncMax(){var m=maxFor(),o=$("ospiti");if(m){o.max=m;if(+o.value>m)o.value=m}else o.removeAttribute("max")}
  $("alloggio").addEventListener("change",syncMax);
  // Nessun canale ancora configurato: restano calendario, appartamento e ospiti; i pulsanti d'invio arrivano col primo canale
  if(!api&&!hasMail&&!hasWa){
    var ms=/[?&]alloggio=(bilocale|trilocale)/.exec(location.search),sel=box.querySelector("select");
    if(ms&&sel&&!box.dataset.apt)sel.value=ms[1];
    syncMax();return;
  }
  var msg=box.querySelector(".bmsg"), more=box.querySelector(".bmore"), msgData=box.querySelectorAll(".msgdata");
  var bGo=box.querySelector('[data-act="go"]'), bPay=box.querySelector('[data-act="pay"]'),
      bMail=box.querySelector('[data-act="mail"]'), bWa=box.querySelector('[data-act="wa"]');
  function show(el,on){el.hidden=!on}
  function say(t,err){msg.textContent=t;msg.className="bmsg"+(err?" err":"");msg.hidden=!t}
  var iso=function(d){return d.getFullYear()+"-"+String(d.getMonth()+1).padStart(2,"0")+"-"+String(d.getDate()).padStart(2,"0")};
  var today=iso(new Date());
  $("alloggio").addEventListener("change",function(){reset()});
  syncMax();

  // modalità
  // i dati personali si chiedono solo dopo le date
  show(bGo,true);show(bPay,!!api);
  msgData.forEach(function(e){show(e,!api)});
  show(bMail,!api&&hasMail);show(bWa,!api&&hasWa);
  function reset(){if(api)show(more,false);say("")}
  ["dal","al","ospiti"].forEach(function(n){$(n).addEventListener("change",reset)});

  function valid(needName){
    var d=$("dal").value,a=$("al").value;
    if(!d||!a){document.getElementById("b-date").click();return false}
    if(d<today||a<=d){say(T.dates,true);return false}
    var g=parseInt($("ospiti").value,10);
    if(!g||g<1){say(T.guests,true);return false}
    var m=maxFor();if(m&&g>m){say(T.maxg.replace("{n}",m),true);return false}
    if(needName){
      if(!$("nome").value.trim()){say(T.name,true);return false}
      var em=$("email").value.trim();
      if(api&&!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(em)){say(T.mail,true);return false}
    }
    return true;
  }
  function q(){return "alloggio="+encodeURIComponent($("alloggio").value)+"&dal="+$("dal").value+"&al="+$("al").value+"&ospiti="+$("ospiti").value}

  bGo.addEventListener("click",function(){
    if(!valid(false))return;
    if(!api){show(more,true);$("nome").focus();return}
    say(T.checking);
    fetch(api+"/disponibilita?"+q(),{headers:{Accept:"application/json"}})
      .then(function(r){if(!r.ok)throw 0;return r.json()})
      .then(function(j){
        if(j&&j.disponibile){
          var t=(j.totale!==undefined&&j.totale!==null)?new Intl.NumberFormat(lang==="it"?"it-IT":"en-GB",{style:"currency",currency:j.valuta||"EUR"}).format(j.totale):"";
          say(t?T.ok.replace("{t}",t):T.ok.replace(/ \S+: \{t\}\./,""));
          show(more,true);$("nome").focus();
        }else say(T.ko,true);
      }).catch(function(){say(T.err,true)});
  });
  f.addEventListener("submit",function(e){e.preventDefault();if(api&&!more.hidden)pay();else bGo.click()});
  function pay(){
    if(!valid(true))return;
    say(T.going);
    var body={alloggio:$("alloggio").value,dal:$("dal").value,al:$("al").value,ospiti:parseInt($("ospiti").value,10),
      nome:$("nome").value.trim(),email:$("email").value.trim(),telefono:$("telefono").value.trim(),lingua:lang};
    fetch(api+"/prenota",{method:"POST",headers:{"Content-Type":"application/json",Accept:"application/json"},body:JSON.stringify(body)})
      .then(function(r){if(!r.ok)throw 0;return r.json()})
      .then(function(j){
        if(j&&typeof j.checkoutUrl==="string"&&/^https:\/\//.test(j.checkoutUrl))window.location.href=j.checkoutUrl;
        else throw 0;
      }).catch(function(){say(T.err,true)});
  }
  bPay.addEventListener("click",pay);

  function day(s){return new Date(s+"T12:00:00").toLocaleDateString(lang==="it"?"it-IT":"en-GB",{weekday:"short",day:"numeric",month:"long",year:"numeric"})}
  function text(){
    var a=T[$("alloggio").value];
    return {s:T.sub.replace("{a}",a),b:T.body.replace("{a}",a).replace("{d}",day($("dal").value)).replace("{p}",day($("al").value))
      .replace("{g}",$("ospiti").value).replace("{n}",$("nome").value.trim()).replace("{t}",$("telefono").value.trim())
      .replace("{e}",$("email").value.trim()).replace("{m}",$("messaggio").value.trim())};
  }
  bMail.addEventListener("click",function(){
    if(!valid(true))return;var t=text();
    window.location.href="mailto:"+C.EMAIL.trim()+"?subject="+encodeURIComponent(t.s)+"&body="+encodeURIComponent(t.b);
  });
  bWa.addEventListener("click",function(){
    if(!valid(true))return;var t=text();
    window.open("https://wa.me/"+waNum+"?text="+encodeURIComponent(t.b),"_blank","noopener");
  });
  // preselezione da query (?alloggio=bilocale)
  var m=/[?&]alloggio=(bilocale|trilocale)/.exec(location.search);if(m&&!box.dataset.apt)$("alloggio").value=m[1];
})();
