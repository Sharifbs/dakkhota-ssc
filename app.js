/* Dakkhota SSC web reader — hash router, lessons, practice tools */
(function () {
  var DK = window.DK || {};
  var BN = '০১২৩৪৫৬৭৮৯', LET = ['ক', 'খ', 'গ', 'ঘ'];
  function bn(n) { return String(n).replace(/\d/g, function (d) { return BN[d]; }); }
  function pad(n) { return n < 10 ? '0' + n : '' + n; }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function $(s, r) { return (r || document).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); }
  function store(k, v) { try { if (v === undefined) return JSON.parse(localStorage.getItem('dk-' + k)); localStorage.setItem('dk-' + k, JSON.stringify(v)); } catch (e) { return null; } }

  /* ---------- reader sign-up (name + phone) ---------- */
  var LEAD_URL = 'https://script.google.com/macros/s/AKfycbwavWNLi93LIgEsWxrQW48ufdaQVXBjqny-_oEU4-bihZrHbwapvUdtRbNJXxQc0TNX/exec';  // Google Apps Script web-app URL
  function normPhone(v) {
    v = String(v || '').replace(/[০-৯]/g, function (d) { return '০১২৩৪৫৬৭৮৯'.indexOf(d); }).replace(/\D/g, '');
    if (v.indexOf('880') === 0) v = v.slice(2); else if (v.indexOf('88') === 0 && v.length === 13) v = v.slice(2);
    return /^01[3-9]\d{8}$/.test(v) ? v : '';
  }
  function sendLead(u) {
    if (!LEAD_URL || !u || u.sent || !window.fetch) return;
    fetch(LEAD_URL, { method: 'POST', mode: 'no-cors', headers: { 'Content-Type': 'text/plain;charset=utf-8' }, body: JSON.stringify({ name: u.name, phone: u.phone, page: u.page || '', at: u.at }) })
      .then(function () { u.sent = 1; store('user', u); }, function () {});
  }
  function gate(done) {
    if (store('user')) return done();
    var w = document.createElement('div'); w.className = 'gate';
    w.innerHTML = '<form class="gate-box" novalidate><div class="gate-ic">📖</div><h2>পড়া শুরু করার আগে</h2><p>একবার তোমার নাম ও মোবাইল নম্বর দাও। এই ফোনে আর চাওয়া হবে না।</p>' +
      '<label>তোমার নাম<input name="n" autocomplete="name" placeholder="যেমন: রাফি আহমেদ" required></label>' +
      '<label>মোবাইল নম্বর<input name="p" type="tel" inputmode="numeric" autocomplete="tel" placeholder="01XXXXXXXXX" required></label>' +
      '<div class="gate-err" hidden></div><button type="submit" class="hm-btn pri">পড়া শুরু করো →</button>' +
      '<small>নতুন অধ্যায়, মডেল টেস্ট ও অফারের খবর জানাতে নম্বরটি ব্যবহার করা হতে পারে। অন্য কারো সাথে শেয়ার করা হবে না।</small></form>';
    document.body.appendChild(w); document.body.classList.add('noscroll');
    var f = $('form', w), err = $('.gate-err', w);
    setTimeout(function () { f.n.focus(); }, 50);
    f.onsubmit = function (e) {
      e.preventDefault();
      var n = f.n.value.trim().replace(/\s+/g, ' '), p = normPhone(f.p.value);
      if (n.length < 2) { err.textContent = 'তোমার নাম লেখো।'; err.hidden = false; return; }
      if (!p) { err.textContent = 'সঠিক ১১ সংখ্যার মোবাইল নম্বর দাও (যেমন 017XXXXXXXX)।'; err.hidden = false; return; }
      var u = { name: n.slice(0, 60), phone: p, page: location.hash, at: new Date().toISOString() };
      store('user', u); sendLead(u);
      w.remove(); document.body.classList.remove('noscroll'); done();
    };
  }

  var app = $('#app'), crumb = $('#crumb');
  var loaded = {};
  DK.ch = {};
  DK.add = function (d) { DK.ch[d.book + '-' + d.num] = d; };

  function load(book, n) {
    var key = book + '-' + n;
    if (DK.ch[key]) return Promise.resolve(DK.ch[key]);
    if (!loaded[key]) loaded[key] = new Promise(function (ok, no) {
      var s = document.createElement('script');
      s.src = 'data/' + book + '/ch' + pad(n) + '.js';
      s.onload = function () { DK.ch[key] ? ok(DK.ch[key]) : no(); };
      s.onerror = no;
      document.head.appendChild(s);
    });
    return loaded[key];
  }
  function chw(b) { return b.lvl === 'ALL' ? 'ইউনিট ' : 'অধ্যায় '; }
  function findBook(id) { return DK.books.filter(function (b) { return b.id === id; })[0]; }

  function band(t, sub) { return '<div class="band"><h1>' + t + '</h1>' + (sub ? '<p>' + sub + '</p>' : '') + '</div>'; }
  function footer() {
    return '<footer><img src="' + DK.icon + '" alt="">© Dakkhota · ষষ্ঠ থেকে দ্বাদশ শ্রেণির ডিজিটাল পাঠশালা<br><a class="wa-line" href="https://wa.me/8801716247713" target="_blank" rel="noopener">যোগাযোগ (WhatsApp): ০১৭১৬-২৪৭৭১৩</a><br>পাঠ্যবইয়ের পাতা: জাতীয় শিক্ষাক্রম ও পাঠ্যপুস্তক বোর্ড (NCTB), বাংলাদেশ</footer>';
  }
  function setView(html, title) {
    app.innerHTML = html + footer();
    document.title = title ? title + ' | Dakkhota' : 'Dakkhota | ষষ্ঠ থেকে দ্বাদশ শ্রেণি';
    window.scrollTo(0, 0);
  }

  /* ---------- views ---------- */
  var ICON = {
    acc: '<path d="M7 3h10a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2z"/><path d="M8 7h8M8 11h2M12 11h2M16 11h0M8 15h2M12 15h2M8 18h8"/>',
    fin: '<path d="M3 10l9-6 9 6"/><path d="M5 10v8M9.5 10v8M14.5 10v8M19 10v8M3 20h18"/>',
    ent: '<path d="M12 3c3 2 5 5 5 9l-2 3H9l-2-3c0-4 2-7 5-9z"/><circle cx="12" cy="10" r="1.6"/><path d="M9 15l-2 4 3-1M15 15l2 4-3-1"/>',
    hac1: '<path d="M4 5h6a2 2 0 0 1 2 2v12a2 2 0 0 0-2-2H4z"/><path d="M20 5h-6a2 2 0 0 0-2 2v12a2 2 0 0 1 2-2h6z"/><path d="M6.5 9h3M6.5 12h3M14.5 9h3M14.5 12h3"/>',
    hac2: '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/><path d="M4 8l6-5 6 7 5-4"/>'
  };
  var TONE = { acc: 'teal', fin: 'indigo', ent: 'amber', hac1: 'navy', hac2: 'plum', hfb1: 'indigo' };
  var LV = { SSC: { t: 'SSC', sub: 'মাধ্যমিক · নবম-দশম শ্রেণি', tone: 'lv-ssc' }, HSC: { t: 'HSC', sub: 'উচ্চ মাধ্যমিক · একাদশ-দ্বাদশ শ্রেণি', tone: 'lv-hsc' } };
  ICON.math = '<path d="M4 4h16v16H4z"/><path d="M8 8h3M9.5 6.5v3M14 8h3M7 15l3 3M10 15l-3 3M14 15.5h3M14 17.5h3"/>';
  ICON.bsh = '<path d="M5 4h9l5 5v11H5z"/><path d="M14 4v5h5M8 13h8M8 16h6"/>';
  ICON.bgr = '<path d="M4 19l6-14h1l6 14M6.5 14h8"/><path d="M18 5v6M15 8h6"/>';
  ICON.bsp = '<path d="M4 6c3-1.5 5-1.5 8 0 3-1.5 5-1.5 8 0v13c-3-1.5-5-1.5-8 0-3-1.5-5-1.5-8 0z"/><path d="M12 6v13"/>';
  ICON.eft = '<circle cx="12" cy="12" r="8"/><path d="M4 12h16M12 4c2.5 2.5 2.5 13.5 0 16M12 4c-2.5 2.5-2.5 13.5 0 16"/>';
  ICON.egc = '<path d="M5 18l4-12h1l4 12M6.5 14h6"/><path d="M15 10h5M15 14h5M15 18h5"/>';
  TONE.math = 'navy'; TONE.c6sci='teal';TONE.c6anp='amber';TONE.c6bgr='teal';TONE.c6cha='plum';TONE.c6egr='teal';TONE.c6eng='indigo';TONE.c6ict='navy';TONE.c6agr='amber';TONE.c6mat='navy'; TONE.spk = 'plum';
  ICON.spk = '<path d="M4 5h12a2 2 0 0 1 2 2v6a2 2 0 0 1-2 2H9l-4 3v-3H4a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2z"/><path d="M7 9h7M7 12h4"/><path d="M20 9h1a1 1 0 0 1 1 1v6a1 1 0 0 1-1 1h-1v2l-3-2h-3"/>'; TONE.bsh = 'amber'; TONE.bgr = 'teal'; TONE.bsp = 'plum'; TONE.eft = 'indigo'; TONE.egc = 'teal';
  ICON.c6mat=ICON.math;ICON.c6cha=ICON.bsh;ICON.c6anp=ICON.bsp;ICON.c6bgr=ICON.bgr;ICON.c6eng=ICON.eft;ICON.c6egr=ICON.egc;
  ICON.c7mat=ICON.math;ICON.c7sap=ICON.bsh;ICON.c7anp=ICON.bsp;ICON.c7bgr=ICON.bgr;ICON.c7eng=ICON.eft;ICON.c7egr=ICON.egc;TONE.c7mat='navy';TONE.c7sap='amber';TONE.c7anp='plum';TONE.c7bgr='teal';TONE.c7eng='indigo';TONE.c7egr='teal';TONE.c7sci='teal';TONE.c7ict='navy';TONE.c7agr='amber';TONE.c7bgs='plum';
  ICON.c8mat=ICON.math;ICON.c8sah=ICON.bsh;ICON.c8anp=ICON.bsp;ICON.c8bgr=ICON.bgr;ICON.c8eng=ICON.eft;ICON.c8egr=ICON.egc;TONE.c8mat='navy';TONE.c8sah='amber';TONE.c8anp='plum';TONE.c8bgr='teal';TONE.c8eng='indigo';TONE.c8egr='teal';TONE.c8isl='teal';TONE.c8ict='navy';TONE.c8agr='amber';TONE.c8bgs='plum';
  ICON.hfb1=ICON.fin||ICON.hac1;
  /* ---------- classes & groups ---------- */
  var GRP = { acc: 'bus', fin: 'bus', ent: 'bus', hac1: 'bus', hac2: 'bus', hfb1: 'bus' };
  var GRPS = [{ k: 'com', t: 'সাধারণ (সবার জন্য)' }, { k: 'sci', t: 'বিজ্ঞান' }, { k: 'bus', t: 'ব্যবসায় শিক্ষা' }, { k: 'hum', t: 'মানবিক' }];
  var CLS = [
    { k: '6', t: 'ষষ্ঠ শ্রেণি', st: 'নিম্ন মাধ্যমিক', lvl: 'C6' }, { k: '7', t: 'সপ্তম শ্রেণি', st: 'নিম্ন মাধ্যমিক', lvl: 'C7' }, { k: '8', t: 'অষ্টম শ্রেণি', st: 'নিম্ন মাধ্যমিক', lvl: 'C8' },
    { k: '9', t: 'নবম-দশম শ্রেণি', st: 'মাধ্যমিক (SSC)', lvl: 'SSC', grp: 1 }, { k: '11', t: 'একাদশ-দ্বাদশ শ্রেণি', st: 'উচ্চ মাধ্যমিক (HSC)', lvl: 'HSC', grp: 1 }];
  function findCls(k) { return CLS.filter(function (c) { return c.k === k; })[0]; }
  function clsBooks(c, g) {
    if (!c || !c.lvl) return [];
    return DK.books.filter(function (b) { var bg = GRP[b.id] || 'com'; return b.lvl === c.lvl && (!g || bg === 'com' || bg === g); });
  }
  function readyN(b) { return (b.chapters || []).filter(function (c) { return c.ready; }).length; }
  function seen() { return store('seen') || {}; }
  function markSeen(b, d, id, t) {
    var s = seen(); s[b.id + '-' + d.num] = 1; store('seen', s);
    store('last', { h: '#' + b.id + '-' + d.num + '-' + id, b: b.t, t: t });
  }
  function subjCard(b) {
    var r = readyN(b), tot = (b.chapters || []).length, sn = seen(), done = 0;
    (b.chapters || []).forEach(function (c) { if (sn[b.id + '-' + c.n]) done++; });
    var meta = b.soon ? 'শীঘ্রই আসছে' : bn(r) + '/' + bn(tot) + ' অধ্যায় খোলা' + (done ? ' · তুমি পড়েছ ' + bn(done) + 'টি' : '');
    var art = '<div class="hm-art"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">' + (ICON[b.id] || ICON.acc) + '</svg><span class="hm-lvtag">' + (b.lvl === 'ALL' ? 'সব শ্রেণি' : b.lvl === 'C6' ? '৬ষ্ঠ' : b.lvl === 'C7' ? '৭ম' : b.lvl === 'C8' ? '৮ম' : b.lvl) + '</span></div>';
    return '<a class="hm-book t-' + (TONE[b.id] || 'navy') + (b.soon ? ' soon' : '') + '" href="' + (b.soon ? '#home' : '#' + b.id) + '">' + art +
      '<div class="hm-bb"><div class="hm-en">' + b.en + '</div><h3>' + b.t + '</h3><div class="hm-meta">' + meta + '</div>' +
      (tot ? '<div class="hm-bar"><i style="width:' + Math.round(100 * (done || r) / tot) + '%"></i></div>' : '<div class="hm-bar"></div>') +
      '<span class="hm-go">' + (b.soon ? 'শীঘ্রই' : (done ? 'আবার পড়ো' : 'পড়া শুরু করো')) + ' <em>→</em></span></div></a>';
  }
  function soonBox(t) { return '<div class="soonbox"><div class="big">📚</div><h3>' + t + ' শীঘ্রই আসছে</h3><p>এই অংশের বই ও নোট তৈরি হচ্ছে। খুব শিগগির যোগ হবে।</p></div>'; }
  function clsPicker() {
    return '<div class="cl-grid">' + CLS.map(function (c) {
      var n = clsBooks(c).length;
      return '<a class="cl-card' + (n ? '' : ' off') + '" href="#c-' + c.k + '"><span class="cl-st">' + c.st + '</span><b>' + c.t + '</b><span class="cl-n">' + (n ? bn(n) + 'টি বই' : 'শীঘ্রই আসছে') + '</span></a>';
    }).join('') + DK.books.filter(function (b) { return b.lvl === 'ALL'; }).map(function (b) {
      return '<a class="cl-card cl-sp" href="#' + b.id + '"><span class="cl-st">⭐ বিশেষ কোর্স</span><b>' + b.t + '</b><span class="cl-n">' + bn(readyN(b)) + 'টি ইউনিট · সব শ্রেণির জন্য</span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">' + ICON[b.id] + '</svg></a>';
    }).join('') + '</div>';
  }
  function home() {
    crumb.textContent = '';
    var me = store('me'), c = me && findCls(me.c), last = store('last');
    var nCh = DK.books.reduce(function (s, b) { return s + readyN(b); }, 0);
    var h = '<section class="hm-hero"><div class="hm-glow"></div>' +
      '<div class="hm-brand"><span class="hm-logo"><img src="' + DK.icon + '" alt=""></span><div><div class="hm-name">Dakkhota</div><div class="hm-tag">দক্ষতা স্মার্ট লার্নিং</div></div></div>' +
      (c ? '<h1 class="hm-h1">তোমার শ্রেণি: <span>' + c.t + '</span></h1><p class="hm-sub">' + c.st + (me.g ? ' · ' + GRPS.filter(function (x) { return x.k === me.g; })[0].t : '') + ' · <a class="hm-chg" href="#c-' + c.k + '">শ্রেণি/বিভাগ বদলাও</a></p>'
         : '<h1 class="hm-h1">ষষ্ঠ থেকে দ্বাদশ শ্রেণির <span>ডিজিটাল পাঠশালা</span></h1><p class="hm-sub">পাঠ্যবইয়ের পাতা, অধ্যায়ভিত্তিক সহজ নোট, বোর্ড প্রশ্ন আর অনুশীলন। সম্পূর্ণ বিনামূল্যে।</p>') +
      (last ? '<a class="hm-last" href="' + last.h + '"><span>▶ যেখানে থেমেছিলে</span><b>' + esc(last.b) + '</b><small>' + esc(last.t) + '</small></a>' : '') +
      '<div class="hm-stats"><div><b>' + bn(DK.books.length) + '</b><span>বই</span></div><div><b>' + bn(nCh) + '</b><span>অধ্যায় পড়া যাচ্ছে</span></div><div><b>ফ্রি</b><span>সবার জন্য</span></div></div></section>';
    if (c) {
      var bs = clsBooks(c, me.g === 'com' ? null : me.g).sort(function (x, y) { return (GRP[y.id] ? 1 : 0) - (GRP[x.id] ? 1 : 0); });
      h += '<h2 class="hm-pick">তোমার বইগুলো</h2>' + (bs.length ? '<div class="hm-books">' + bs.map(subjCard).join('') + '</div>' : soonBox(c.t));
      h += '<h2 class="hm-pick">অন্য শ্রেণি</h2>';
    } else h += '<h2 class="hm-pick">তোমার শ্রেণি বেছে নাও</h2>';
    setView(h + clsPicker());
  }
  function classPage(k, g) {
    var c = findCls(k); if (!c) return home();
    var me = store('me') || {};
    if (!c.grp) g = null; else if (!g) g = me.c === k && me.g ? me.g : 'com';
    store('me', { c: k, g: c.grp ? g : null });
    crumb.textContent = c.t;
    var h = '<section class="lv-head lv-ssc"><a class="lv-back" href="#home">← হোম</a><span class="lv-big">' + c.t + '</span><p>' + c.st + '</p></section>';
    if (c.grp) h += '<div class="gp-tabs">' + GRPS.map(function (x) {
      var n = x.k === 'com' ? clsBooks(c).filter(function (b) { return !GRP[b.id]; }).length : clsBooks(c).filter(function (b) { return GRP[b.id] === x.k; }).length;
      return '<a class="gp' + (x.k === g ? ' on' : '') + (n ? '' : ' off') + '" href="#c-' + k + '-' + x.k + '">' + x.t + (n ? '' : ' <i>শীঘ্রই</i>') + '</a>';
    }).join('') + '</div>';
    var bs = clsBooks(c, g === 'com' ? null : g);
    if (c.grp && g === 'com') bs = bs.filter(function (b) { return !GRP[b.id]; });
    bs.sort(function (x, y) { return (GRP[y.id] ? 1 : 0) - (GRP[x.id] ? 1 : 0); });
    var gb = c.grp && g !== 'com' ? bs.filter(function (b) { return GRP[b.id] === g; }) : bs;
    h += gb.length ? '<div class="hm-books">' + bs.map(subjCard).join('') + '</div>' : soonBox(c.t + (c.grp && g !== 'com' ? ' (' + GRPS.filter(function (x) { return x.k === g; })[0].t + ')' : ''));
    var sp2 = DK.books.filter(function (b) { return b.lvl === 'ALL'; });
    if (sp2.length) h += '<h2 class="hm-pick">বিশেষ কোর্স</h2><div class="cl-grid">' + sp2.map(function (b) { return '<a class="cl-card cl-sp" href="#' + b.id + '"><span class="cl-st">⭐ বিশেষ কোর্স</span><b>' + b.t + '</b><span class="cl-n">' + bn(readyN(b)) + 'টি ইউনিট · সব শ্রেণির জন্য</span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">' + ICON[b.id] + '</svg></a>'; }).join('') + '</div>';
    setView(h, c.t);
  }
  function level(lv) { classPage(lv === 'HSC' ? '11' : '9'); }

  function book(b) {
    crumb.textContent = b.t;
    var h = b.cover ? '<img class="coverimg" src="' + b.cover + '" alt="' + b.t + ' বইয়ের প্রচ্ছদ">' : '';
    h += band((b.lvl === 'ALL' || b.lvl === 'C6' || b.lvl === 'C7' || b.lvl === 'C8' ? '' : b.lvl + ' ') + b.t, b.cls);
    if (b.contents) h += '<div class="card"><div class="ct">📖 বইয়ের সূচিপত্র</div><img class="pageimg" src="' + b.contents + '" alt="সূচিপত্র"><div class="zoomhint">ছবিতে চাপ দিলে বড় করে দেখা যাবে</div></div>';
    h += '<div class="card"><div class="ct">📚 অধ্যায়সমূহ</div><div class="links">' + b.chapters.map(function (c) {
      return '<a class="lnk' + (c.ready ? '' : ' off') + '" href="#' + b.id + '-' + c.n + '"><span class="no">' + bn(c.n) + '</span>' + c.t + (c.ready ? (c.part ? '<span class="tag">চলমান</span>' : '') : '<span class="tag">শীঘ্রই</span>') + '</a>';
    }).join('') + '</div></div>';
    if (b.id === 'acc') h += '<div class="card"><div class="ct">📝 পরীক্ষার প্রস্তুতি</div><div class="links"><a class="lnk" href="#acc-mcqt"><span class="no">⏱</span>এমসিকিউ মডেল টেস্ট (অধ্যায়ভিত্তিক, পূর্ণাঙ্গ ও বোর্ড প্রশ্ন)</a><a class="lnk" href="#acc-mt"><span class="no">✓</span>পূর্ণাঙ্গ মডেল টেস্ট — সৃজনশীল (বোর্ড ২০২৪–২০২৫)</a></div></div>';
    h += '<div class="pager"><a href="#home">🏠 হোম</a><span></span><span></span></div>';
    setView(h, b.t);
  }

  function seq(d) {
    return d.lessons.map(function (l, i) { return { id: 'l' + (i + 1), t: 'পাঠ ' + bn(i + 1) + ': ' + l.t }; })
      .concat(d.qsets.map(function (q) { return { id: q.id, t: q.t }; }));
  }

  function chapter(b, d) {
    crumb.textContent = b.t + ' · ' + chw(b) + bn(d.num);
    var base = '#' + b.id + '-' + d.num + '-';
    var h = band(chw(b) + bn(d.num) + ': ' + d.title, d.en);
    h += '<div class="grid2"><div class="card"><div class="ct">📘 পাঠ ও সহজ ব্যাখ্যা</div><div class="links">' +
      d.lessons.map(function (l, i) { return '<a class="lnk" href="' + base + 'l' + (i + 1) + '"><span class="no">' + bn(i + 1) + '</span>' + l.t + '</a>'; }).join('') +
      '</div></div><div class="card"><div class="ct">📝 প্রশ্ন ও অনুশীলন</div><div class="links">' +
      d.qsets.map(function (q, i) {
        return '<a class="lnk q" href="' + base + q.id + '"><span class="no">' + ['✍', '🧩', '✔', '🏛', '➕'][i % 5] + '</span>' + q.t + (q.soon ? '<span class="tag">শীঘ্রই</span>' : '') + '</a>';
      }).join('') + (b.id === 'acc' ? '<a class="lnk q" href="#acc-mcqt-' + d.num + '"><span class="no">⏱</span>এমসিকিউ মডেল টেস্ট (সময় ধরে)</a>' : '') + '</div></div></div>';
    h += '<div class="pager"><a href="#' + b.id + '">← সূচিপত্র</a><a href="#home">🏠 হোম</a><a href="' + base + 'l1">শুরু করো →</a></div>';
    setView(h, chw(b) + bn(d.num) + ': ' + d.title);
  }

  function pager(b, d, id) {
    var s = seq(d), i = s.map(function (x) { return x.id; }).indexOf(id), base = '#' + b.id + '-' + d.num + '-';
    var prev = i > 0 ? '<a href="' + base + s[i - 1].id + '">← আগের পাঠ</a>' : '<a href="#' + b.id + '-' + d.num + '">← অধ্যায়</a>';
    var next = i < s.length - 1 ? '<a href="' + base + s[i + 1].id + '">পরের পাঠ →</a>' : '<a href="#' + b.id + '">সূচিপত্র →</a>';
    return '<div class="pager">' + prev + '<a href="#' + b.id + '-' + d.num + '">📚 অধ্যায়</a>' + next + '</div>';
  }

  function lesson(b, d, k) {
    var l = d.lessons[k - 1];
    crumb.textContent = b.t + ' · ' + chw(b) + bn(d.num);
    var h = band(b.t + ' · ' + chw(b) + bn(d.num), d.title);
    h += '<div class="card lesson"><div class="ct"><span class="ic">📘</span>পাঠ ' + bn(k) + ': ' + l.t + '</div>';
    var imgs = l.pages.map(function (p) { return '<img class="pageimg" loading="lazy" src="img/' + b.id + '/book/' + p + '.webp" alt="পাঠ্যবইয়ের পাতা">'; }).join('') + (l.pages.length ? '<div class="zoomhint">বইয়ের পাতায় চাপ দিলে বড় করে পড়া যাবে</div>' : '');
    var trm = l.terms ? '<div class="sub">📖 Word Meanings (শব্দার্থ)</div><div class="content">' + l.terms + '</div>' : '';
    var nts = l.html ? '<div class="sub">💡 সহজ ব্যাখ্যা ও নোট</div><div class="content">' + l.html + '</div>' : '';
    if (l.top) { h += nts + trm + '<div class="sub">📄 বইয়ের পাতা</div>' + imgs; }
    else {
      h += imgs + trm.replace('Word Meanings (শব্দার্থ)', 'পরিভাষা (শব্দার্থ)');
      if (l.solve) h += '<div class="sub">✅ এই পাতার প্রশ্ন ও কাজের সমাধান</div><div class="content solve">' + l.solve + '</div>';
      h += nts;
    }
    h += pager(b, d, 'l' + k) + '</div>';
    setView(h, 'পাঠ ' + bn(k) + ': ' + l.t);
    markSeen(b, d, 'l' + k, chw(b) + bn(d.num) + ' · পাঠ ' + bn(k) + ': ' + l.t);
    enhance();
  }

  function qset(b, d, q) {
    crumb.textContent = b.t + ' · ' + chw(b) + bn(d.num);
    var h = band(b.t + ' · ' + chw(b) + bn(d.num), d.title);
    h += '<div class="card lesson"><div class="ct"><span class="ic">📝</span>' + q.t + '</div>';
    if (q.quiz) h += quizHTML(b, d, q);
    else if (q.images && q.images.length) {
      h += q.images.map(function (im) { return '<div class="qimg">' + (im.cap ? '<div class="cap">' + im.cap + '</div>' : '') + '<img class="pageimg" loading="lazy" src="' + im.src + '" alt="' + esc(im.cap || q.t) + '"></div>'; }).join('');
    } else if (q.soon) {
      h += '<div class="soonbox"><div class="big">🏛</div><h3>' + q.t + ' শীঘ্রই যুক্ত হবে</h3><p>' + (q.id === 'board' ? 'এই অংশে বিভিন্ন বোর্ড ও সালের প্রশ্ন সাজিয়ে দেওয়া হবে। ততক্ষণ সৃজনশীল ও বহুনির্বাচনি অংশ অনুশীলন করো।' : 'এই অংশের প্রশ্ন ও সমাধান খুব শিগগির যোগ হবে। ততক্ষণ পাঠগুলো পড়ে নাও।') + '</p></div>';
    } else {
      var hasQA = /class="qa"/.test(q.html), hasCQ = /class="cq"/.test(q.html);
      h += '<div class="tools">' + (hasQA ? '<button class="btn alt" id="tgQA">🙈 উত্তর লুকাও (নিজে যাচাই)</button>' : '') +
        (hasCQ ? '<button class="btn teal" id="tgCQ">সব উত্তর দেখাও</button>' : '') + '</div>';
      h += '<div class="content" id="qc">' + q.html + '</div>';
    }
    h += pager(b, d, q.id) + '</div>';
    setView(h, q.t);
    markSeen(b, d, q.id, chw(b) + bn(d.num) + ' · ' + q.t.replace(/<[^>]+>/g, ''));
    enhance();
    if (q.quiz) bindQuiz(b, d, q);
  }

  /* ---------- MCQ quiz ---------- */
  function quizHTML(b, d, q) {
    var h = '<div class="score" id="score"></div>', last = null;
    q.quiz.forEach(function (it, i) {
      if (it.stem && it.stem !== last) h += '<div class="stem">' + it.stem + '</div>';
      last = it.stem;
      var long = it.o.some(function (o) { return o.replace(/<[^>]+>/g, '').length > 22; });
      h += '<div class="qz" data-i="' + i + '"><div class="qq"><span class="n">' + bn(i + 1) + '.</span>' + it.q + '</div><div class="ops' + (long ? ' one' : '') + '">' +
        it.o.map(function (o, j) { return '<button class="op" data-j="' + j + '"><span class="l">' + LET[j] + '</span><span>' + o + '</span></button>'; }).join('') +
        '</div><div class="fb"></div></div>';
    });
    return h;
  }
  function bindQuiz(b, d, q) {
    var key = 'quiz-' + b.id + '-' + d.num + (q.id && q.id !== 'mcq' ? '-' + q.id : ''), st = store(key) || {};
    function mark(box, j, save) {
      var i = +box.dataset.i, a = q.quiz[i].a, ops = $$('.op', box), fb = $('.fb', box);
      box.classList.add('done');
      ops[a].classList.add('ok');
      if (j !== a) { ops[j].classList.add('bad'); fb.className = 'fb n'; fb.textContent = '✗ ভুল হয়েছে। সঠিক উত্তর: (' + LET[a] + ')'; }
      else { fb.className = 'fb y'; fb.textContent = '✓ সঠিক!'; }
      if (save) { st[i] = j; store(key, st); }
      score();
    }
    function score() {
      var done = Object.keys(st).length, ok = Object.keys(st).filter(function (i) { return st[i] === q.quiz[i].a; }).length;
      $('#score').innerHTML = 'সঠিক: <b>' + bn(ok) + '</b> · ভুল: <b>' + bn(done - ok) + '</b> · বাকি: <b>' + bn(q.quiz.length - done) + '</b> / ' + bn(q.quiz.length) + '<button class="btn" id="reset">↺ আবার শুরু</button>';
      $('#reset').onclick = function () { st = {}; store(key, st); qset(b, d, q); };
    }
    $$('.qz').forEach(function (box) {
      $$('.op', box).forEach(function (op) { op.onclick = function () { mark(box, +op.dataset.j, true); }; });
      var i = box.dataset.i; if (st[i] !== undefined) mark(box, st[i], false);
    });
    score();
  }

  /* ---------- enhancements: tables scroll, CQ answer toggles, blur answers, lightbox ---------- */
  function enhance() {
    $$('.content table').forEach(function (t) {
      if (t.parentNode.classList.contains('tw')) return;
      var w = document.createElement('div'); w.className = 'tw'; t.parentNode.insertBefore(w, t); w.appendChild(t);
    });
    $$('.content .cq').forEach(function (cq) {
      var ans = $$(':scope > .ans', cq); if (!ans.length) return;
      var box = document.createElement('div'); box.className = 'anss';
      ans[0].parentNode.insertBefore(box, ans[0]); ans.forEach(function (a) { box.appendChild(a); });
      var bt = document.createElement('button'); bt.className = 'btn showans'; bt.textContent = '👁 উত্তর দেখুন';
      box.parentNode.insertBefore(bt, box);
      bt.onclick = function () { var o = cq.classList.toggle('open'); bt.textContent = o ? '🙈 উত্তর লুকাও' : '👁 উত্তর দেখুন'; };
    });
    var tq = $('#tgQA');
    if (tq) tq.onclick = function () {
      var on = $('#qc').classList.toggle('hideans');
      $$('#qc .qa .a').forEach(function (a) { a.classList.remove('show'); });
      tq.textContent = on ? '👁 উত্তর দেখাও' : '🙈 উত্তর লুকাও (নিজে যাচাই)';
    };
    var tc = $('#tgCQ');
    if (tc) tc.onclick = function () {
      var all = $$('#qc .cq'), open = !all.every(function (c) { return c.classList.contains('open'); });
      all.forEach(function (c) { c.classList.toggle('open', open); var b = $('.showans', c); if (b) b.textContent = open ? '🙈 উত্তর লুকাও' : '👁 উত্তর দেখুন'; });
      tc.textContent = open ? 'সব উত্তর লুকাও' : 'সব উত্তর দেখাও';
    };
    /* 🔊 text-to-speech for English phrases */
    var canSay = 'speechSynthesis' in window;
    $$('.content .say').forEach(function (el) {
      if (!canSay || el.dataset.sv) return; el.dataset.sv = 1;
      var txt = el.textContent.replace(/[\u2700-\u27BF\u{1F000}-\u{1FAFF}✗✓]/gu, '').replace(/\s+/g, ' ').trim();
      var bt = document.createElement('button'); bt.className = 'saybtn'; bt.type = 'button'; bt.title = 'শোনো'; bt.textContent = '🔊';
      bt.onclick = function () {
        speechSynthesis.cancel();
        var u = new SpeechSynthesisUtterance(txt); u.lang = 'en-US'; u.rate = +(store('rate') || 0.9);
        var v = speechSynthesis.getVoices().filter(function (x) { return /^en(-|_)(US|GB)/.test(x.lang); })[0]; if (v) u.voice = v;
        speechSynthesis.speak(u);
      };
      el.insertBefore(bt, el.firstChild);
    });
    /* 🎤 voice recorder for speaking tasks */
    $$('.content .rec').forEach(function (box) {
      if (box.dataset.rv) return; box.dataset.rv = 1;
      if (!(navigator.mediaDevices && window.MediaRecorder)) { box.innerHTML = '<small>এই ব্রাউজারে রেকর্ডিং সমর্থিত নয়। ফোনের ভয়েস রেকর্ডার ব্যবহার করো।</small>'; return; }
      var b = document.createElement('button'); b.className = 'btn recbtn'; b.type = 'button'; b.textContent = '🎤 রেকর্ড শুরু করো';
      var au = document.createElement('audio'); au.controls = true; au.style.display = 'none';
      box.appendChild(b); box.appendChild(au);
      var mr = null, chunks = [];
      b.onclick = function () {
        if (mr && mr.state === 'recording') { mr.stop(); return; }
        navigator.mediaDevices.getUserMedia({ audio: true }).then(function (st) {
          chunks = []; mr = new MediaRecorder(st);
          mr.ondataavailable = function (e) { chunks.push(e.data); };
          mr.onstop = function () { st.getTracks().forEach(function (t) { t.stop(); }); au.src = URL.createObjectURL(new Blob(chunks, { type: mr.mimeType || 'audio/webm' })); au.style.display = 'block'; b.textContent = '🎤 আবার রেকর্ড করো'; b.classList.remove('on'); };
          mr.start(); b.textContent = '⏹ থামাও'; b.classList.add('on');
        }, function () { alert('মাইক্রোফোন ব্যবহারের অনুমতি দাও।'); });
      };
    });
    $$('.pageimg').forEach(function (im) { im.onclick = function () { $('#lbimg').src = im.src; $('#lb').classList.add('on'); }; });
  }
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('.hideans .qa .a'); if (a) a.classList.add('show');
  });
  $('#lb').onclick = function (e) { if (e.target.id !== 'lbimg') $('#lb').classList.remove('on'); };

  /* ---------- router: #home, #acc, #acc-1, #acc-1-l3, #acc-1-mcq ---------- */
  function route() {
    $('#lb').classList.remove('on');
    if (DK.timer) { clearInterval(DK.timer); DK.timer = null; }
    var p = (location.hash || '').replace(/^#/, '').split('-').filter(Boolean);
    if (p[0] === 'lvl' && (p[1] === 'SSC' || p[1] === 'HSC')) return level(p[1]);
    if (p[0] === 'c') return classPage(p[1], p[2]);
    var b = p[0] && findBook(p[0]);
    if (!b || b.soon) return home();
    if (!p[1]) return book(b);
    if (!store('user')) { book(b); return gate(route); }
    if (p[1] === 'mt') return modelTests(b);
    if (p[1] === 'mcqt') return mcqTest(b, p[2]);
    var n = +p[1], c = b.chapters.filter(function (x) { return x.n === n; })[0];
    if (!c || !c.ready) return book(b);
    app.innerHTML = '<div class="card" style="margin-top:14px;text-align:center">লোড হচ্ছে…</div>';
    load(b.id, n).then(function (d) {
      if (!p[2]) return chapter(b, d);
      var m = /^l(\d+)$/.exec(p[2]);
      if (m && d.lessons[m[1] - 1]) return lesson(b, d, +m[1]);
      var q = d.qsets.filter(function (x) { return x.id === p[2]; })[0];
      return q ? qset(b, d, q) : chapter(b, d);
    }, function () { app.innerHTML = '<div class="card">এই অধ্যায়টি লোড করা যায়নি। পেজটি আবার খুলে দেখো।</div>'; });
  }

  /* ---------- MCQ model tests: #acc-mcqt (menu), #acc-mcqt-all, #acc-mcqt-5 ---------- */
  function shuffle(a) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  function pickUnits(units, k) {
    var out = [], n = 0;
    shuffle(units).forEach(function (u) { if (n + u.i.length <= k) { out.push(u); n += u.i.length; } });
    return out;
  }
  function mcqTest(b, sel) {
    if (!DK.mcq) {
      app.innerHTML = '<div class="card" style="margin-top:14px;text-align:center">লোড হচ্ছে…</div>';
      var s = document.createElement('script'); s.src = 'data/acc/mcq.js';
      s.onload = function () { mcqTest(b, sel); };
      s.onerror = function () { app.innerHTML = '<div class="card">প্রশ্নব্যাংক লোড করা যায়নি।</div>'; };
      return document.head.appendChild(s);
    }
    if (!DK.mcqb) {
      var s2 = document.createElement('script'); s2.src = 'data/acc/mcqb.js';
      s2.onload = function () { mcqTest(b, sel); };
      s2.onerror = function () { DK.mcqb = {}; mcqTest(b, sel); };
      return document.head.appendChild(s2);
    }
    var M = DK.mcq, MB = DK.mcqb, chs = Object.keys(M).map(Number).sort(function (x, y) { return x - y; });
    var BK = Object.keys(MB).filter(function (k) { return k.indexOf('mt') !== 0; });
    var MK = Object.keys(MB).filter(function (k) { return k.indexOf('mt') === 0; });
    function bLink(k) { return '<a class="lnk" href="#acc-mcqt-b' + k + '"><span class="no">✎</span>' + MB[k].t + ' · ' + bn(MB[k].u.reduce(function (s, u) { return s + u.i.length; }, 0)) + 'টি প্রশ্ন' + bestTag('b' + k) + '</a>'; }
    crumb.textContent = b.t + ' · এমসিকিউ মডেল টেস্ট';
    var best = store('mcqbest') || {};
    function bestTag(k) { return best[k] !== undefined ? '<span class="tag">সেরা ' + bn(best[k]) + '%</span>' : ''; }
    if (!sel) {
      var h = band('এমসিকিউ মডেল টেস্ট', 'সময় ধরে পরীক্ষা · প্রতিবার নতুন প্রশ্ন');
      h += '<div class="card"><div class="box def"><div class="bt">⏱ নিয়ম</div><p>প্রতি প্রশ্নে ১ মিনিট সময়। উত্তর দাগিয়ে শেষে “জমা দাও” চাপো; সময় শেষ হলে নিজে থেকেই জমা হবে। জমা দেওয়ার পর সঠিক-ভুল ও নম্বর দেখাবে। প্রতিবার প্রশ্নব্যাংক থেকে নতুন করে প্রশ্ন বাছাই হয়।</p></div>' +
        '<div class="ct">🎓 পূর্ণাঙ্গ (বোর্ড পরীক্ষার মতো)</div><div class="links"><a class="lnk" href="#acc-mcqt-all"><span class="no">৩০</span>সব অধ্যায় মিলিয়ে · ৩০টি প্রশ্ন · ৩০ মিনিট' + bestTag('all') + '</a></div>' +
        '<div class="ct" style="margin-top:14px">📚 অধ্যায়ভিত্তিক</div><div class="links">' + chs.map(function (n) {
          return '<a class="lnk" href="#acc-mcqt-' + n + '"><span class="no">' + bn(n) + '</span>' + M[n].t + ' · ২০টি প্রশ্ন' + bestTag(n) + '</a>';
        }).join('') + '</div>' + (MK.length ? '<div class="ct" style="margin-top:14px">📝 নির্বাচিত মডেল টেস্ট (সময় ধরে)</div><div class="links">' + MK.map(bLink).join('') + '</div>' : '') +
        (BK.length ? '<div class="ct" style="margin-top:14px">🏛 বোর্ড পরীক্ষার প্রশ্ন (হুবহু, সময় ধরে)</div><div class="links">' + BK.map(bLink).join('') + '</div>' : '') + '</div><div class="pager"><a href="#' + b.id + '">← সূচিপত্র</a><a href="#home">🏠 হোম</a><span></span></div>';
      return setView(h, 'এমসিকিউ মডেল টেস্ট');
    }
    var bkey = sel.charAt(0) === 'b' ? sel.slice(1) : null;
    var full = sel === 'all', n = full || bkey ? 0 : +sel;
    if (bkey && !MB[bkey]) return mcqTest(b);
    if (!bkey && !full && !M[n]) return mcqTest(b);
    var units = [];
    if (bkey) MB[bkey].u.forEach(function (u) { units.push({ c: 0, u: u }); });
    else if (full) {
      var per = {}; shuffle(chs).forEach(function (c, i) { per[c] = i < 6 ? 3 : 2; });
      chs.forEach(function (c) { pickUnits(M[c].u, per[c]).forEach(function (u) { units.push({ c: c, u: u }); }); });
    } else pickUnits(M[n].u, 20).forEach(function (u) { units.push({ c: n, u: u }); });
    var items = [], hq = '', k = 0;
    units.forEach(function (x) {
      if (x.u.s) hq += '<div class="stem">' + x.u.s + '</div>';
      x.u.i.forEach(function (it) {
        items.push(it);
        var long = it.o.some(function (o) { return o.replace(/<[^>]+>/g, '').length > 22; });
        hq += '<div class="qz" data-i="' + k + '"><div class="qq"><span class="n">' + bn(k + 1) + '.</span>' + it.q + (full ? ' <span class="chtag">অ. ' + bn(x.c) + '</span>' : '') + '</div><div class="ops' + (long ? ' one' : '') + '">' +
          it.o.map(function (o, j) { return '<button class="op" data-j="' + j + '"><span class="l">' + LET[j] + '</span><span>' + o + '</span></button>'; }).join('') + '</div><div class="fb"></div></div>';
        k++;
      });
    });
    var total = items.length, secs = total * 60, left = secs, ans = {}, done = false;
    var title = bkey ? MB[bkey].t + ' · এমসিকিউ' : full ? 'পূর্ণাঙ্গ এমসিকিউ মডেল টেস্ট' : 'অধ্যায় ' + bn(n) + ': ' + M[n].t;
    var h2 = band(title, bn(total) + 'টি প্রশ্ন · ' + bn(total) + ' মিনিট · পূর্ণমান ' + bn(total));
    h2 += '<div class="card lesson"><div class="score" id="tbar"><span id="tleft"></span><span id="tans"></span><button class="btn" id="tsub">জমা দাও</button></div><div id="tres"></div>' + hq + '</div>';
    h2 += '<div class="pager"><a href="#acc-mcqt">← সব মডেল টেস্ট</a><a href="#' + b.id + '">সূচিপত্র</a><span></span></div>';
    setView(h2, title);
    function fmtT(t) { var m = Math.floor(t / 60), s = t % 60; return bn(m) + ':' + bn(s < 10 ? '0' + s : s); }
    function bar() {
      $('#tleft').innerHTML = done ? 'পরীক্ষা শেষ' : '⏱ বাকি সময়: <b>' + fmtT(left) + '</b>';
      $('#tans').innerHTML = 'উত্তর দিয়েছ: <b>' + bn(Object.keys(ans).length) + '</b> / ' + bn(total);
    }
    $$('.qz').forEach(function (box) {
      $$('.op', box).forEach(function (op) {
        op.onclick = function () {
          if (done) return;
          $$('.op', box).forEach(function (o) { o.classList.remove('sel'); });
          op.classList.add('sel'); ans[box.dataset.i] = +op.dataset.j; bar();
        };
      });
    });
    function submit() {
      if (done) return; done = true; clearInterval(DK.timer); DK.timer = null;
      var ok = 0, skip = 0;
      $$('.qz').forEach(function (box) {
        var i = box.dataset.i, a = items[i].a, ops = $$('.op', box), fb = $('.fb', box), j = ans[i];
        box.classList.add('done'); ops[a].classList.add('ok');
        if (j === undefined) { skip++; fb.className = 'fb n'; fb.textContent = '— উত্তর দেওয়া হয়নি। সঠিক উত্তর: (' + LET[a] + ')'; }
        else if (j === a) { ok++; fb.className = 'fb y'; fb.textContent = '✓ সঠিক!'; }
        else { ops[j].classList.add('bad'); fb.className = 'fb n'; fb.textContent = '✗ ভুল। সঠিক উত্তর: (' + LET[a] + ')'; }
      });
      var pct = Math.round(ok * 100 / total), g = pct >= 80 ? 'A+' : pct >= 70 ? 'A' : pct >= 60 ? 'A−' : pct >= 50 ? 'B' : pct >= 40 ? 'C' : pct >= 33 ? 'D' : 'F';
      var key = bkey ? 'b' + bkey : full ? 'all' : n; if (best[key] === undefined || pct > best[key]) { best[key] = pct; store('mcqbest', best); }
      $('#tres').innerHTML = '<div class="box ex"><div class="bt">📊 ফলাফল</div><p style="font-size:17px">প্রাপ্ত নম্বর: <b>' + bn(ok) + ' / ' + bn(total) + '</b> (' + bn(pct) + '%) · গ্রেড (আনুমানিক): <b>' + g + '</b></p>' +
        '<p>সঠিক ' + bn(ok) + ' · ভুল ' + bn(total - ok - skip) + ' · উত্তর দেওয়া হয়নি ' + bn(skip) + ' · সময় লেগেছে ' + fmtT(secs - left) + '</p>' +
        '<p>নিচে প্রতিটি প্রশ্নের সঠিক উত্তর সবুজ ও তোমার ভুল উত্তর লাল রঙে দেখানো হয়েছে।</p><button class="btn teal" id="tagain">↻ ' + (bkey ? 'আবার দাও' : 'নতুন প্রশ্নে আবার দাও') + '</button></div>';
      $('#tagain').onclick = function () { mcqTest(b, sel); };
      $('#tsub').style.display = 'none'; bar(); window.scrollTo(0, 0);
    }
    $('#tsub').onclick = submit;
    bar();
    DK.timer = setInterval(function () { left--; bar(); if (left <= 0) submit(); }, 1000);
  }

  function modelTests(b) {
    var show = function () {
      crumb.textContent = b.t + ' · মডেল টেস্ট';
      setView(band(b.t, DK.mt.title) + '<div class="card lesson content">' + DK.mt.html + '</div><div class="pager"><a href="#' + b.id + '">← সূচিপত্র</a><span></span><span></span></div>', 'মডেল টেস্ট');
      enhance();
    };
    if (DK.mt) return show();
    var s = document.createElement('script'); s.src = 'data/acc/mt.js'; s.onload = show;
    s.onerror = function () { app.innerHTML = '<div class="card">পাতাটি লোড করা যায়নি।</div>'; };
    document.head.appendChild(s);
  }
  function theme(t) { document.documentElement.setAttribute('data-theme', t); store('theme', t); var b = $('#themeBtn'); if (b) b.textContent = t === 'dark' ? '☀️' : '🌙'; }
  theme(store('theme') || (window.matchMedia && matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light'));
  if ($('#themeBtn')) $('#themeBtn').onclick = function () { theme(document.documentElement.getAttribute('data-theme') === 'dark' ? 'light' : 'dark'); };
  window.addEventListener('hashchange', route);
  sendLead(store('user'));
  route();
})();
