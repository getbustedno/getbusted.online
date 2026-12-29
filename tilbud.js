/*
 * Tilbud på nettsidene. Samme fil på getbusted.no og getbusted.online: endres den ene, kopier til den andre.
 *
 * Viser det aktive tilbudet som en stripe øverst (forsiden og anledningssidene, ikke hjelp og juridiske sider)
 * og i Busted+-ruta under priser. Alt regnes ut fra klokka: før «fra» og etter «til» vises ingenting,
 * og en side som står åpen når fristen går ut, fjerner tilbudet selv.
 *
 * Landet leses fra <html lang>. Land uten egen oppføring får ikke noe tilbud.
 *
 * NYTT TILBUD: legg en ny oppføring i TILBUD. «pris» og «etter» kan utelates (f.eks. når en ny pakke slippes),
 * da endres ikke prisruta. Prisene må være godkjent og ligge inne i butikkene først.
 *   bareIos: true  = prisen gjelder bare i App Store, og det skrives på siden.
 *                    Sett til false når Google Play har samme pris.
 *   merk           = valgfri kort setning etter prisen når bareIos er false.
 * Test en dato: legg ?tilbud=2026-12-31T12:00 til i adressen.
 */
(function () {
  var TILBUD = [
    { // «Gjør årets siste kupp», godkjent 26. des 2026
      no: { fra: '2026-12-26T00:00:00+01:00', til: '2027-01-01T00:00:00+01:00', pris: '249 kr', bareIos: false,
            tag: 'Årets siste kupp', h: 'Busted+ til 249 kr', p: 'Alle pakker, også de som kommer i 2027. Du betaler én gang.', etter: 'Fra 1. januar koster det 299 kr.' },
      sv: { fra: '2026-12-26T00:00:00+01:00', til: '2027-01-01T00:00:00+01:00', pris: '249 kr', bareIos: false,
            tag: 'Årets sista kap', h: 'Busted+ för 249 kr', p: 'Alla paket, även de som kommer 2027. Du betalar en gång.', etter: 'Från 1 januari kostar det 299 kr.' },
      da: { fra: '2026-12-26T00:00:00+01:00', til: '2027-01-01T00:00:00+01:00', pris: '179 kr.', bareIos: false,
            tag: 'Årets sidste kup', h: 'Busted+ til 179 kr.', p: 'Alle pakker, også dem der kommer i 2027. Du betaler én gang.', etter: 'Fra 1. januar koster det 199 kr.' },
      en: { fra: '2026-12-26T00:00:00+00:00', til: '2027-01-01T00:00:00+00:00', pris: '£19.99', bareIos: false, merk: 'UK price.',
            tag: 'Last steal of the year', h: 'Busted+ for £19.99', p: 'Every pack, even the ones coming in 2027. You pay once.', etter: 'It goes up to £22.99 on 1 January.' },
      'en-IE': { fra: '2026-12-29T00:00:00+00:00', til: '2027-01-01T00:00:00+00:00', pris: '€22.99', bareIos: false,
            tag: 'Last steal of the year', h: 'Busted+ for €22.99', p: 'Every pack, even the ones coming in 2027. You pay once.', etter: 'It goes up to €26.99 on 1 January.' },
      de: { fra: '2026-12-29T00:00:00+01:00', til: '2027-01-01T00:00:00+01:00', pris: '22,99 €', bareIos: false,
            tag: 'Letzter Coup des Jahres', h: 'Busted+ für 22,99 €', p: 'Alle Pakete, auch die für 2027. Du zahlst einmal.', etter: 'Ab 1. Januar kostet es 26,99 €.' },
      fi: { fra: '2026-12-29T00:00:00+02:00', til: '2027-01-01T00:00:00+02:00', pris: '22,99 €', bareIos: false,
            tag: 'Vuoden viimeinen löytö', h: 'Busted+ hintaan 22,99 €', p: 'Kaikki paketit, myös vuonna 2027 tulevat. Maksat kerran.', etter: 'Hinta on 26,99 € 1. tammikuuta alkaen.' },
      'sv-FI': { fra: '2026-12-29T00:00:00+02:00', til: '2027-01-01T00:00:00+02:00', pris: '22,99 €', bareIos: false,
            tag: 'Årets sista kap', h: 'Busted+ för 22,99 €', p: 'Alla paket, även de som kommer 2027. Du betalar en gång.', etter: 'Från 1 januari kostar det 26,99 €.' }
    }
  ];
  var TX = {
    no: { igjen: function (n) { return n === 1 ? '1 dag igjen' : n + ' dager igjen'; }, siste: 'Siste dag', ios: 'Prisen gjelder i App Store.', knapp: 'Hent appen', knappIos: 'Åpne App Store', felt: 'Tilbud', anker: '#last-ned' },
    sv: { igjen: function (n) { return n === 1 ? '1 dag kvar' : n + ' dagar kvar'; }, siste: 'Sista dagen', ios: 'Priset gäller i App Store.', knapp: 'Hämta appen', knappIos: 'Öppna App Store', felt: 'Erbjudande', anker: '#download' },
    da: { igjen: function (n) { return n === 1 ? '1 dag tilbage' : n + ' dage tilbage'; }, siste: 'Sidste dag', ios: 'Prisen gælder i App Store.', knapp: 'Hent appen', knappIos: 'Åbn App Store', felt: 'Tilbud', anker: '#download' },
    en: { igjen: function (n) { return n === 1 ? '1 day left' : n + ' days left'; }, siste: 'Last day', ios: 'UK price, App Store only.', knapp: 'Get the app', knappIos: 'Open the App Store', felt: 'Offer', anker: '#download' },
    de: { igjen: function (n) { return n === 1 ? 'Noch 1 Tag' : 'Noch ' + n + ' Tage'; }, siste: 'Letzter Tag', ios: 'Der Preis gilt im App Store.', knapp: 'App holen', knappIos: 'App Store öffnen', felt: 'Angebot', anker: '#download' },
    fi: { igjen: function (n) { return n === 1 ? '1 päivä jäljellä' : n + ' päivää jäljellä'; }, siste: 'Viimeinen päivä', ios: 'Hinta on voimassa App Storessa.', knapp: 'Hanki sovellus', knappIos: 'Avaa App Store', felt: 'Tarjous', anker: '#download' }
  };
  TX['sv-FI'] = TX.sv;
  TX['en-IE'] = Object.assign({}, TX.en, { ios: 'App Store price.' });
  var IOS = 'https://apps.apple.com/app/id6822369497';
  var PLAY = 'https://play.google.com/store/apps/details?id=no.getbusted.app';

  var lang = document.documentElement.lang || '';
  var tx = TX[lang];
  var main = document.querySelector('main');
  if (!tx || !main || main.classList.contains('article') || main.querySelector('.article')) return;

  var test = /[?&]tilbud=(\d{4}-\d\d-\d\d(?:T\d\d:\d\d)?)/.exec(location.search);
  var forskyv = test ? new Date(test[1].length > 10 ? test[1] : test[1] + 'T12:00').getTime() - Date.now() : 0;
  function naa() { return Date.now() + forskyv; }

  var o = null;
  TILBUD.forEach(function (x) { var t = x[lang]; if (!o && t && naa() >= Date.parse(t.fra) && naa() < Date.parse(t.til)) o = t; });
  if (!o) return;

  var css = document.createElement('style');
  css.textContent =
    '.tb{background:var(--lime);color:#1E1E1E}' +
    '.tb .wrap{display:flex;align-items:center;gap:14px 28px;padding-top:16px;padding-bottom:16px}' +
    '.tb-t{flex:1 1 auto;min-width:0}' +
    '.tb-k{display:flex;flex-wrap:wrap;align-items:center;gap:6px 10px;font-weight:800;font-size:15px;line-height:1.2}' +
    '.tb-d{background:#1E1E1E;color:var(--lime);border-radius:999px;padding:3px 11px;font-size:14px;white-space:nowrap}' +
    '.tb-h{font-weight:900;font-style:italic;text-transform:uppercase;font-size:clamp(32px,4.4vw,50px);line-height:1;margin:7px 0 5px}' +
    '.tb-p{font-size:17px;line-height:1.35;font-weight:600;margin:0}' +
    '.tb-b{flex:none;background:#1E1E1E;color:var(--lime);text-decoration:none;font-weight:900;font-style:italic;text-transform:uppercase;font-size:19px;line-height:1;padding:17px 24px;border-radius:14px}' +
    '.tb-b:hover{background:#000}.tb-b:focus-visible{outline:3px solid #1E1E1E;outline-offset:3px}' +
    '.price.plus .tb-n{color:var(--muted);margin-top:8px}' +
    '@media(max-width:700px){.tb .wrap{flex-direction:column;align-items:stretch}.tb-b{text-align:center}.tb-p{font-size:16px}}';
  document.head.appendChild(css);

  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text) e.textContent = text; return e; }

  // Hele kalenderdager til siste gyldige dag, i landets tid (tidssonen står i «til»).
  function dagerIgjen() {
    var off = /([+-])(\d\d):(\d\d)$/.exec(o.til), ms = (off[1] === '-' ? -1 : 1) * (+off[2] * 60 + +off[3]) * 6e4;
    return Math.floor((Date.parse(o.til) - 1 + ms) / 864e5) - Math.floor((naa() + ms) / 864e5);
  }
  var lagt = [], angre = [];
  var stripe = el('aside', 'tb'); stripe.setAttribute('aria-label', tx.felt);
  var wrap = el('div', 'wrap'), t = el('div', 'tb-t'), k = el('p', 'tb-k'), dag = el('span', 'tb-d');
  k.appendChild(el('span', '', o.tag)); k.appendChild(dag);
  t.appendChild(k); t.appendChild(el('p', 'tb-h', o.h));
  t.appendChild(el('p', 'tb-p', [o.p, o.etter, o.bareIos ? tx.ios : o.merk].filter(Boolean).join(' ')));
  var a = el('a', 'tb-b', o.bareIos ? tx.knappIos : tx.knapp), ua = navigator.userAgent;
  a.href = o.lenke || (o.bareIos || /iPhone|iPad|iPod/.test(ua) ? IOS : /Android/.test(ua) ? PLAY : document.querySelector(tx.anker) ? tx.anker : '/' + tx.anker);
  wrap.appendChild(t); wrap.appendChild(a); stripe.appendChild(wrap);
  main.insertBefore(stripe, main.firstChild); lagt.push(stripe);

  var plus = o.pris && document.querySelector('.price.plus');
  if (plus) {
    var amt = plus.querySelector('.amt');
    if (amt) { var vanlig = amt.textContent; amt.textContent = o.pris; angre.push(function () { amt.textContent = vanlig; }); }
    else { amt = el('div', 'amt', o.pris); plus.firstElementChild.appendChild(amt); lagt.push(amt); }
    var merke = el('span', 'tag', o.tag), note = el('p', 'tb-n', [o.etter, o.bareIos ? tx.ios : o.merk].filter(Boolean).join(' '));
    plus.lastElementChild.appendChild(merke); plus.lastElementChild.appendChild(note); lagt.push(merke, note);
  }

  function oppdater() {
    if (naa() >= Date.parse(o.til)) {
      lagt.forEach(function (e) { e.remove(); }); angre.forEach(function (f) { f(); });
      clearInterval(ur); return;
    }
    var n = dagerIgjen(); dag.textContent = n > 0 ? tx.igjen(n) : tx.siste;
  }
  var ur = setInterval(oppdater, 15000);
  document.addEventListener('visibilitychange', oppdater);
  oppdater();
})();
