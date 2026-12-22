# EY Studios site — working rules

Static GitHub Pages site served at https://eystudios.com.tr (CNAME). Each sector demo is a single
self-contained HTML file in the repo root.

## Rules for every page (existing and new)

- **Reload always starts at the top.** Every page must include, inside `<head>`:
  ```html
  <script>
  try{history.scrollRestoration='manual';if(location.hash)history.replaceState(null,'',location.pathname+location.search);if(location.protocol!='file:'&&/\.html$/.test(location.pathname))history.replaceState(null,'',location.pathname.replace(/(^|\/)index\.html$/,'$1').replace(/\.html$/,'')+location.search+location.hash);}catch(e){}
  addEventListener('pageshow',function(){var h=document.documentElement,b=h.style.scrollBehavior;h.style.scrollBehavior='auto';scrollTo(0,0);h.style.scrollBehavior=b});
  </script>
  ```
- **Clean URLs.** Links between pages never end in `.html`: use `/` for the home page and `/berber`,
  `/masa?masa=7` etc. for pages (GitHub Pages serves the file without the extension). The head script above also
  strips `.html` from the address bar when an old link is opened. Share demo links as `eystudios.com.tr/berber?m=..`.
- **Resilience block.** Every page carries the `<!-- ey-guard -->` block right after `<meta charset>` (copy it from
  any page): IntersectionObserver fallback for old browsers, image retry after a connection blip, service worker
  registration, and a `<noscript>` style that un-hides `.rv` reveals and preloaders. `/sw.js` retries page loads for
  ~4 s, then serves the last cached copy or a Turkish 'bağlantı bekleniyor' page; bump `VER` when changing it. Its
  header comment has a one-line kill switch. Reveal/preloader content must never stay hidden if a script fails.
- **Mobile first.** Test at 320, 360, 390 (touch, @2–3x) and desktop widths: no horizontal overflow,
  no clipped or overlapping text, and long words in every language must wrap.
- **Touch must work without a long press.** Use passive `touchstart`/`touchmove` for canvas effects,
  never block native scrolling, and disable text selection/callout on interactive heroes.
  Exception: a scroll-driven "film" section may limit each fast gesture to one chapter (see the
  film script in `dis-klinigi-super.html`); it must release native scrolling at the film's start and end.
- **Performance.** Keep WebGL/canvas pages smooth on phones: integer canvas sizes, a low pixel
  budget, no `backdrop-filter` over animated canvases, and pause rendering when off-screen.
- **Demo conventions.** Demo pages are `noindex`. They have the fixed `← EY Studios örnek çalışma` link
  to `/`, which hides while the footer is visible so it never covers the footer credit
  "Tasarım & geliştirme: EY Studios". WhatsApp number is `905306284284`. The language choice is
  stored in localStorage under `ey-lang`, and the default language is Turkish. Booking messages go
  to the business in Turkish.
- **Home page language.** `eyPick()` (head of `index.html`, copied in `404.html`) opens the page in the visitor's browser
  language, with unsupported languages falling back to English. Search engine crawlers and English-language phones in
  Türkiye get Turkish. Never switch on `navigator.language` alone: Googlebot reports en-US and would index the page in English.
  `index.html` itself is written in Turkish; every language's full texts (Turkish included, for switching back) are in
  `media/dil/<lang>.js` (20 languages; ar/fa are right-to-left), downloaded only when needed. When a text changes: edit `index.html`,
  `tr.js` and the other nineteen files, then raise `eyDV` in the head. Address visitors formally in every language.
- **Legal pages and 404 languages.** `kvkk`, `acik-riza`, `cerez-politikasi` hold the Turkish text (the binding one); other languages are in
  `media/dil/yasal-<lang>.js`, loaded by `media/dil/sayfa.js` (raise `V` there and `?v=` in the pages after a change).
- **Demo languages.** Demos without their own language menu (12 of them) are written in Turkish and shown in English to foreign visitors:
  `<!-- ey-dil -->` block in the head, translator `media/dil/ornek.js`, texts `media/dil/ornek/<page>.js` (Turkish → English; raise `?v=` after a
  change). The page script keeps working in Turkish, so WhatsApp messages stay Turkish; code that reads visible text must use
  `data-tr` first. New Turkish text in such a demo needs a line in its file.
- **Back link on phones.** The `← EY Studios örnek çalışma` text always stays visible (owner's request, 22 Dec: never shrink it to an arrow); the `<!-- ey-geri -->` block only makes it a little smaller.
- **Dental demo film.** `dis-klinigi-super.html` draws ready-made frames from `media/dis/film/{d,m}/` (d 1920×1080, m 900×1500; positions in the
  `FP` list), no live 3D. To re-render: `cd araclar/dis-film; git show 8d35c68:dis-klinigi-super.html > h.html; patch h.html h.patch;
  node ren.js d|m; python3 web.py d|m` (last live-3D version of the page plus render hooks; delete `h.html` and `k_*` afterwards).
  `sw.js` skips these frames.
  The player (`EN` in the page script) runs in a worker on an OffscreenCanvas, with an in-page fallback; test both (`delete window.OffscreenCanvas`).
  Wheel/touch listeners are non-passive only while the film is on screen. Do not add letter-spacing, blur or per-word opacity transitions back.
- **Home page sections.** In every language each section fills one screen on common sizes, with the content centred; layouts exist from watch to 4K.
  Check a change at 360×740, 390×844, 1366×768 and 1920×1080 in the longest languages (de, el, ru).
- **Home page speed.** PageSpeed is 100 on phone and desktop; keep it: no layout reads (`scrollY`, `getBoundingClientRect`, `offset*`)
  while the page loads, and hero shots need their small phone versions (`media/hero/d-N-s.webp` 680 px, `m-N-s.webp` 240 px).
- **Home page design.** Flat cobalt opening and closing (`.hero-shell`, `.closing`), two quiet tones in between, real clients
  first. Headings use Onest 600 (`media/fonts/onest*.woff2`), never 700/800, max. ~4.5rem.
  No eyebrow labels above headings, no uppercase labels, no glow, ticker, grid pattern or scroll-reveal. Layout rules are in
  the "Sayfa düzeni" block at the end of the page's `<style>`. The share image is `og-image.jpg` (`og-image.png` is the old one, kept for old links).
- `zeynep_alkoc.html` is now only a redirect to https://zeynepalkoc.av.tr (live since 14 Dec, CRLF line endings — preserve
  them). Her site lives in the separate repo `emreyukseltr/zeynepalkoc` (CNAME zeynepalkoc.av.tr); make her changes there.
  Her requests (13 Nov): no quotes/aphorisms, no script signature of her name, title written as "Arabulucu Avukat", address
  "1. Noterliğin yanı, No: 2". A professional photo is coming to replace zeynep.jpg.
- Luna Bijuteri's shop lives only at lunabijuteri.com, served from the separate repo `emreyukseltr/lunabijuteri`
  (index.html, images in `img/`). Make every Luna change there. Products live in `products.json` (deleted ones go to `trash.json`, restorable in the panel; index.html keeps an inline
  fallback list, used only if products.json fails to load); Yağmur edits them herself at lunabijuteri.com/panel.html, which writes to the repo through the GitHub API with a
  fine-grained token (never handle or store that token). The owner locks the token with Yağmur's own password at
  panel.html?kurulum (`panel-key.json` holds only the AES-GCM ciphertext); she logs in with the password. Her IBAN for
  havale/EFT lives in `settings.json`, editable in the panel. She paid the 2.000 TL panel fee on 15 Dec 2026. Both free revisions are now used (2nd on 18 Dec: order codes + Facebook link); every further change is 500 TL. `luna.html` here is just a redirect to
  lunabijuteri.com (noindex). Deal: 8.500 TL total, fully paid (last 3.000 on 10 Nov 2026); 2 free bulk
  updates (one used on 10 Nov), then 500 TL per bulk update, or a one-time 2.000 TL self-service product panel. Products follow
  Yağmur's stock table: each has a code (e.g. ELK003KK). Since 18 Dec 2026, at Yağmur's request, WhatsApp order and product-question messages show the code as "[Kod: ...]" after the name; product cards still show names only. Product names come from Yağmur herself.

## Workflow

- **Start of every session:** read the private handover note in the Teklif Defteri artifact (collection `notes`,
  doc `handover`) with ArtifactData before answering. It holds open jobs and client context; never ask the owner
  to repeat it, and keep it updated there (never in this public repo) when a job moves forward.

- Develop on the working branch, then fast-forward `main` (the owner approved direct publishing).
- Talk to the owner in Turkish. When writing messages in another language for them, always add a
  Turkish translation below.
- Sales outreach is an ongoing A/B test of opening angles. Every offer message the owner approves
  is logged (business, sector, city, channel, opening angle, offer, full text, status) in the
  owner's private "Teklif Defteri" artifact: https://claude.ai/artifact/Pyk8zdrZEnmW6h4y75F1Wn
  (collection `outreach`). Give each new batch different opening angles; when a prospect replies,
  read the log, say which angle worked and update its status. Never put prospect data in this repo.
  Exception: a prospect's own logo for a sales preview may go in `onizleme/` (loaded by `taki.html?lg=`);
  delete it if the deal does not happen.
- Before writing any offer, check yourself (never ask the owner) whether the prospect already has a site: query
  dns.google (allowed host) for name combinations (ad+soyad, soyad, dr/opdr/uzmdr/prof/av/dt + soyad, + branş) across
  .com .com.tr .net .tr .av.tr .dr.tr .gen.tr .org .info, and web-search the name with city and specialty. Report only
  real matches; parked domains (dns-parking, parity, afternic) don't count.
- Every offer message includes both the prospect's own demo link and a live client site as proof
  ("şu an yayında olan bir müşterimizin sitesi", e.g. lunabijuteri.com for shops/jewellery), plus
  eystudios.com.tr and @eystudios.tr. Write to people the owner already knows from his personal
  Instagram account; to strangers from @eystudios.tr.
