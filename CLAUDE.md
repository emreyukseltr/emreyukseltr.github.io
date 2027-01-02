# EY Studios site — working rules

Static GitHub Pages site served at https://eystudios.com.tr (CNAME). Each sector demo is a single
self-contained HTML file in the repo root.

## Rules for every page (existing and new)

- **Reload always starts at the top.** Every page must include, inside `<head>`:
  ```html
  <script>
  try{history.scrollRestoration='manual';if(location.hash)history.replaceState(null,'',location.pathname+location.search);if(location.protocol!='file:'&&/\.html$/.test(location.pathname))history.replaceState(null,'',location.pathname.replace(/(^|\/)index\.html$/,'$1').replace(/\.html$/,'')+location.search+location.hash);}catch(e){}
  (function(){var d=0;['wheel','touchmove','keydown','mousedown'].forEach(function(t){addEventListener(t,function(){d=1},{passive:true,once:true})});addEventListener('pageshow',function(e){if(d&&!e.persisted)return;var h=document.documentElement,b=h.style.scrollBehavior;h.style.scrollBehavior='auto';scrollTo(0,0);h.style.scrollBehavior=b})})();
  </script>
  ```
  The `pageshow` line leaves a visitor alone who already scrolled, tapped or typed while the page was still loading (1 Jan 2027: on slow connections they were thrown back to the top). Generators copy this block from `avukat.html`.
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
  film script in `dis-klinigi.html`); it must release native scrolling at the film's start and end.
- **Performance.** Keep WebGL/canvas pages smooth on phones: integer canvas sizes, a low pixel
  budget, no `backdrop-filter` over animated canvases, and pause rendering when off-screen.
- **Demo conventions.** Demo pages are `noindex`. They have the fixed `← EY Studios örnek çalışma` link
  to `/`, an oval button that stays visible at the very bottom too (owner's request, 22 Dec): the `<!-- ey-geri -->` block
  reserves 58 px under the footer so it never covers the credit "Tasarım & geliştirme: EY Studios". WhatsApp number is `905306284284`. The language choice is
  stored in localStorage under `ey-lang`, and the default language is Turkish. Booking messages go
  to the business in Turkish.
- **Home page is built (23 Dec, for speed).** Edit only `araclar/ana/kaynak.html`, then run `node araclar/ana/kur.js`; never edit `index.html`, `media/ana.css` or `media/ana.js` by hand.
  The build puts only the first screen's styles in the page, the rest (`ana.css`, `ana.js`, language file) is fetched right after the first paint; versions come from the content. The first
  screen's phone picture is embedded (`gom:` paths; `python3 araclar/ana/kahraman.py` renews the AVIF copies) and its English and German texts too. All home page tools below write to `kaynak.html`.
  Rules quoted elsewhere for `index.html` (eyDV, sections, scripts) mean `kaynak.html`. Keep `index.html` under 43 KB gzip: above that phones need one more round trip.
- **Home page language.** `eyPick()` (head of `index.html`, copied in `404.html`) opens the page in the visitor's browser
  language, with unsupported languages falling back to English. Search engine crawlers and English-language phones in
  Türkiye get Turkish. Never switch on `navigator.language` alone: Googlebot reports en-US and would index the page in English.
  `index.html` itself is written in Turkish; every language's full texts (Turkish included, for switching back) are in
  `media/dil/<lang>.js` (20 languages; ar/fa are right-to-left), downloaded only when needed. When a text changes: edit `index.html`,
  `tr.js` and the other nineteen files, then raise `eyDV` in the head. Address visitors formally in every language.
- **Legal pages and 404 languages.** `kvkk`, `acik-riza`, `cerez-politikasi` hold the Turkish text (the binding one); other languages are in
  `media/dil/yasal-<lang>.js`, loaded by `media/dil/sayfa.js` (raise `V` there and `?v=` in the pages after a change).
- **Demo languages.** Demos without their own language menu are written in Turkish and shown in English to foreign visitors:
  `<!-- ey-dil -->` block in the head, translator `media/dil/ornek.js`, texts `media/dil/ornek/<page>.js` (Turkish → English; raise `?v=` after a
  change). The page script keeps working in Turkish, so WhatsApp messages stay Turkish; code that reads visible text must use
  `data-tr` first. New Turkish text in such a demo needs a line in its file.
- **Back link on phones.** The `← EY Studios örnek çalışma` text always stays visible (owner's request, 22 Dec: never shrink it to an arrow); the `<!-- ey-geri -->` block only makes it a little smaller. When something lies
  under it on the first screen and the bottom right corner is free, the block's script moves it to the right (`html.ey-sag`).
- **Footers stay thin (owner's request, 22 Dec).** No giant brand words, photos or stacked columns: about 110-180 px on desktop and 140-300 px on phones
  (legal and health texts may need more). Samples get this from `<!-- ey-alt -->`, written by `python3 araclar/altbilgi/uygula.py`; change it there.
- **Jeweller demo.** `kuyumcu.html` first shows a picture of its own 3D ring (`media/kuyumcu/yuzuk-{d,m}.webp`), never a drawing. After changing the ring, the diamond or the first row of
  `KD`/`KM`, run `node araclar/kuyumcu/ilk-kare.js`. The band is thin in the story and in the designer at 2 mm (default); it thickens into a classic wedding band only with the width slider (up to 8 mm). Cards move in whole steps, never half cut.
  Owner's request, 1 Jan 2027: the ring must travel down the page with the scroll while turning round and round, smoothly, on every device. The turn is coupled to scrolling (`cur.ry + y * .0008` on top of its own slow turn); never clamp or remove that
  coupling, never leave a still picture. Live 3D runs wherever a real graphics card is behind WebGL (also with reduced motion, and when the browser refuses `failIfMajorPerformanceCaveat`); elsewhere `filmKur()` plays pre-rendered loops with the same pose and angle:
  `media/kuyumcu/film/v` (384 frames), `h` (light copies, `hafif.py`), `q` (every 4th frame as key frames for fast scrolling, `hizli.py`), old WebP loops for browsers without WebCodecs. Raise `FV` when film files change; after re-rendering with `film.js` run `hafif.py` and `hizli.py` again.
  The diamond must never hop (owner's complaint, 1 Jan 2027). Each film frame therefore holds two layers, the band and the head (diamond with prongs): every loop is shot with the same camera, upright and focused on the ring (only the tilt differs, list `VK` in the page, which `film.js` reads),
  and the page places each layer on its own (`halkaU`, `basU`, `yer()`), so the stone's centre stays put while turning and when one tilt fades into the next. Never go back to warping ring and stone together, never shoot loops with different `oran`/`f`/`rz`, and keep neighbouring tilts at most .08 apart. The frame layout is in `kutu.py` (`duzen`) and must match `duzen()` in the page.
  The diamond must not seem to grow and shrink while turning either (owner's complaint, 2 Jan 2027). Causes were the six prongs standing out of the stone (the outline breathed 10 % every 2 s), a 16-cornered girdle, dark edge facets melting into the background and glints that swelled past the edge. So: prongs lie flat on the stone
  (`TEL`, `tirnak()`, the same path in the shader's `dBas`; at most .004 outside the girdle), the girdle has 64 segments (`yay()`), the outline always keeps a little light (`diaMat`), glints change brightness, not size, and the mouse tilts the ring sideways only (tilting it forward changes the stone's height). Check with `node araclar/kuyumcu/boy.js 1366 768 0` (and `1`): the visible width may vary by 3 points at most.
  The band is drawn in 12 strips (`katla()`): each strip darkens with its silhouette and then adds its colour, and overlaps the next by .06 px. Exactly touching strips leave single black pixels blinking in the gold on graphics cards. The black around the ring must decode to Y 16, U 128, V 128 (ffmpeg `accurate_rnd`), otherwise a faint violet box shows around the stone.
  Loops passed only in transit (`z.ge`) load and play their light copy first and switch to the full one when the ring slows down; on slow lines every light copy comes first.
  Close-up (second row of `KD`/`KM`): never larger than the ready-made frame allows (loop `b`, ring about 1040 px; 1.12 desktop, 1.55 phone), otherwise it looks blurred (owner's complaint, 1 Jan 2027). Quality may drop only while scrolling (`hO`), at rest it returns to full size (`durgun`, `dO`).
  Look (1 Jan 2027, owner asked for the best animated, highest quality version): the diamond is traced through its real 57 facet planes in the shader, pavé stones included; white glints (`ISI`) sit on fixed points of the ring and depend only on its angle, one light sweep runs
  at the opening and after a metal or design change; the close-up names the parts of the cut (`ANA`: Tabla, Taç 33, Kemer, Külah 24 facets); gold dust is `#toz` (off with reduced motion). Both renderers share this code, so film frames are rendered without the glints.
  Product pictures and the two moving-light videos in `media/kuyumcu/urun/` are Blender/Cycles renders of the same ring, no drawings: scripts and how-to in `araclar/kuyumcu/urun/` (`urun.py`, `video.py`, `detay.py` sharpens small video frames with the still, `paketle.py`). Videos lie over their still picture (`.oy`), play only on screen and never with reduced motion or data saver.
  `film.js` renders from the repo page, or from another file with `SAYFA=…`; try a new material there first, look at one loop, then render all.
  `/kuyumcu?durum` shows what a device uses (3D or film, card, pictures per second): ask the owner for a screenshot of it before guessing.
- **Renovation demo.** The hero of `tadilat.html` stacks a drawing and the finished photo (`media/tadilat/cizim*.webp`, `mutfak-*.webp`, same frame, so replace
  them as a pair); the text exists twice, one copy per layer (the second is `aria-hidden`): change both.
- **Dental demo film.** `dis-klinigi.html` (called `dis-klinigi-super.html` before 22 Dec 2026) draws ready-made frames from `media/dis/film/{d,m}/` (d 1920×1080, m 900×1500; positions in the
  `FP` list), no live 3D. To re-render: `cd araclar/dis-film; git show 8d35c68:dis-klinigi-super.html > h.html; patch h.html h.patch;
  node ren.js d|m; python3 web.py d|m` (last live-3D version of the page plus render hooks; delete `h.html` and `k_*` afterwards).
  `sw.js` skips these frames.
  The player (`EN` in the page script) runs in a worker on an OffscreenCanvas, with an in-page fallback; test both (`delete window.OffscreenCanvas`).
  Wheel/touch listeners are non-passive only while the film is on screen. A wheel that never pauses must keep
  moving through the film (short rest at each stop), otherwise the page looks frozen; test with continuous wheel events for 15 s. Do not add letter-spacing, blur or per-word opacity transitions back.
- **Home page sections.** In every language each section fills one screen on common sizes, with the content centred; layouts exist from watch to 4K.
  Check a change at 360×740, 390×844, 1366×768 and 1920×1080 in the longest languages (de, el, ru).
- **Home page scripts wait for the whole page.** `ana.js` is only downloaded early and runs after `DOMContentLoaded`: on a slow line the first paint comes before the end of the HTML. Test: `node araclar/ana/yavas.js`.
- **Home page speed.** PageSpeed is 100 on phone and desktop; keep it: no layout reads (`scrollY`, `getBoundingClientRect`, `offset*`)
  while the page loads, and hero shots need their small phone versions (`media/hero/d-N-s.webp` 680 px, `m-N-s.webp` 240 px).
- **Home page design.** Flat cobalt opening and closing (`.hero-shell`, `.closing`), two quiet tones in between, real clients
  first. Headings use Onest 600 (`media/fonts/onest*.woff2`), never 700/800, max. ~4.5rem.
  No eyebrow labels above headings, no uppercase labels, no glow, ticker, grid pattern or scroll-reveal. Layout rules are in
  the "Sayfa düzeni" block at the end of the page's `<style>`. The share image is `og-image.jpg` (`og-image.png` is the old one, kept for old links).
- **Home page showcase (owner's request, 23 Dec).** Exactly six main professions as buttons (lawyer, dentist, jeweller, restaurant, estate agent, hotel), all visible,
  never a sideways-scrolling row; the button of the sample on show is always lit. On phones the showcase comes right after the two hero buttons, price and client lines below it.
- **Home page founder section (`#hakkimda`, owner's request, 30 Dec).** "Merhaba, ben Emre": first person, no school, no photo, "me and three colleagues" without names (so `#hakkimizda` says a team of four), a dark navy business card that turns over (QR to WhatsApp, white plate) with lightning on its front (owner's request; canvas in the same script, draws only on screen, one still frame with reduced motion). Texts in 20 languages and layout come from
  `araclar/ornek/yeni/ana/hakkimda.py` (then `node araclar/ana/kur.js`); the age is written in every language, raise it on the birthday. `#hakkimizda` right after it speaks as "biz".
- **Home page samples.** The home page shows only 12 chosen cards, each with a short recording of the real page (`media/vitrin/v-<name>.mp4`, made by `araclar/gorsel/canli.js`; they play one at a time, once, only on screen
  or under the mouse). Cards, profession index and the 20 language files come from `araclar/ornek/yeni/ana/uygula.py` (texts `kart1-4.py`; read `araclar/ornek/README.md`); run it again after adding a sample, it also updates the number on the button.
  All samples live in `/ornekler` (`araclar/fabrika/liste.py` + `ornekler.py`; opens filtered with `?k=saglik` or `?q=berber`); the sector chips and "Tüm örnekleri göster" on the home page lead there. The name box (`eyBag()`, sessionStorage `ey-ad`) adds `?m=` to every sample link. Index links carry
  `data-sek` (label key) and `data-d` (sample address): in Turkish they open the profession page, in other languages the sample.
- **Samples page (`/ornekler`, owner's requests, 23 Dec).** A tap on a card opens the sample directly: never put a preview window (phone/tablet/desktop) in between. It has the home button, the 20-language menu
  (texts `araclar/fabrika/galeri_dil.py` → `media/dil/galeri/<lang>.js`) and the up button; home and up button come from `araclar/meslek/kur.py` (`EV`, `UPB`, `UPJ`), also for profession and guide pages.
  Cards play a 4-second recording of real use (`media/ornekler/<page>.mp4`, `araclar/fabrika/kayit.js`), at most three at a time, once each, loaded only on screen. Record again when a sample's first screen changes.
- **New samples are built, not hand-written.** `araclar/fabrika/s/<page>.txt` + `python3 araclar/fabrika/kur.py <page>`; steps in `araclar/ornek/README.md`. Never edit the HTML of these pages.
  Walk-in venues (`steakhouse`, `butik-otel`, `balikci`): `motor/yuru.js` turns photos plus depth maps into one camera walk (scene lists `s/<page>.sahne.json`, `d` landscape and `m` portrait; distances in one shared unit);
  `motor/yurusayfa.js` binds it to the page (captions, sign, sound). Never walk far inside one photo (side objects stretch like rubber): add an intermediate picture, see `araclar/fabrika/uret/yuru/ara`. Openings (arch, glazed door) are transparent in the picture and the next scene is drawn behind them. All pictures were generated
  for the sample (note in its footer); most fish in `balikci` are licensed free stock photos cut out with `uret/yuru/stok.py`, because generated fish come out as the wrong species. `butik-otel` and `balikci` use flat planes (`yuz` in the scene list, scripts in `uret/yuru/kutu`) instead of depth maps plus a new sharp picture every few steps, so straight lines stay straight; keep it that way (in `balikci` every room picture is projected from the same master wall and counter, `kutu/tek.py` + `kare.py`, with a steady camera height, so nothing slides or doubles in a cross-fade), and raise `?v=` when a picture changes under the same name. After changing the first scene renew `ilk-d.webp`/`ilk-m.webp`: they are the engine's own first frame, so nothing jumps when the canvas takes over.
  Pages with a render as first picture need it renewed after a change (`kule` film, `dondurma` poster, `havuz` `ilk-d`/`ilk-m`). `/vitrinac/` is generated too (from the shop system in the private repo): never edit it here.
- **Hidden samples.** A sample missing from `liste.py` was taken down on purpose: do not bring one back from git history without the owner's word.
- **Profession pages.** 18 Turkish pages (`/avukat-web-sitesi`, `/qr-menu` …) are generated, never edited by hand: texts in
  `araclar/meslek/veri.py`, layout in `kur.py`, `sayfa.css`, `sayfa.js`; run `python3 araclar/meslek/kur.py` (also writes the sitemap). Pictures: `cek.js`,
  then `resim.py`. They are indexed, so each needs its own real content. Rules stated there keep their source link and careful wording. Prices must match the home page.
- **Services, guides, price calculator.** The services section and its texts in 20 languages come from `araclar/ornek/yeni/ana/hizmet.py`, the domain
  check card from `alanad.py` (asks `dns.google` only when the button is pressed, then the official registries over RDAP for free-looking .com/.net/.org: 404 = definitely free;
  .tr has no RDAP, so it stays "boşta görünüyor"; all mentioned in the legal pages). Seven guides, `/rehber` and
  `/web-sitesi-fiyatlari` are generated by `araclar/meslek/rehber.py` (texts `rehber_veri.py`, tools `rehber.js`, calculator `hesap.js`), never edited by
  hand; it stops if its package list differs from the home page. The calculator is optional: packages must stay directly selectable. Extras have no
  published price ("fiyatı görüşmede netleşir") until the owner gives one. English for the calculator: `media/dil/ornek/web-sitesi-fiyatlari.js`.
  Security testing (`/siber-guvenlik-testi`) is offered only with the site owner's written permission; never publish findings about a tested site.
  Names on the home page (owner's request, 23 Dec): `#musteriler` = "Müşterilerimiz" (sites we built, never rename it), right after it `#referanslar` = "Referanslarımız"
  (Cafe Capella, VDK Adisyon), and after the services `#guvenlik` = "Siber güvenlik testi yaptıklarımız" (the same two). The last two, with their 20 languages, come from
  `araclar/ornek/yeni/ana/guvenlik.py`. Tested sites are never shown as sites we built; only with their owner's consent.
  Client screenshots: `python3 araclar/gorsel/musteri.py` writes the small copies and the blurred first view; the script at the end of `index.html` starts
  downloading them at the visitor's first touch or after 3 s (not earlier, for PageSpeed).
- **Sample links.** `?m=` name, `?c=` city or address, `?w=` WhatsApp number, `?ig=` Instagram. Test names with Turkish letters
  (`İnci Işığı Çiğ`): a logo with `overflow:hidden` needs block padding, otherwise the dot of İ and the tail of ş/ç are cut off.
  Every sample has a share picture (`<!-- ey-og -->`, `media/paylas/<page>.jpg`); renew it when the page's look changes.
- **Interactive section per sample.** 13 older samples have one trade-specific section between `<!-- ey-oyun -->` marks (guard clipper in `berber`, venue planner in
  `davet`, deadline calendar in `avukat`, pulse counter in `doktor`, province map in `kargo` …). Edit `araclar/etkilesim/<page>.html` (English: `<page>.en.json`,
  sentences with numbers: regexes at the end of `media/dil/ornek/<page>.js`), then `python3 araclar/etkilesim/uygula.py <page>`; never edit the block in the page.
  Photos or photoreal renders only, no drawings (owner's taste); render scripts are in `araclar/etkilesim/uretim`. Canvases stop off-screen and never block scrolling.
  `avukat` lists public holidays by date only up to 2027: add the religious holidays of new years to `DN`, and keep the legal articles next to each deadline.
- **Real pictures only (owner's request, 22 Dec).** No drawn scenes in the samples: photos, video or photoreal pieces cut from photos. On phones the main subject of
  a photo must stay whole (`object-position` or a separate `-m` crop); check at 390. Video blocks come from `araclar/gorsel/video.html` (`<!-- ey-video -->`): muted, loaded
  only when near, paused off-screen, poster always present; encode with `vd.sh`. Photo search in the free Pexels archive: `al.py` + `bul.py` (index files are not in the repo).
  Movable parts are separate cut-outs over a photo: needle in `oto-servis` (angle = -100.6 + 35.15 × value), lit windows in `otel` (`ev-isik` over `ev`), garden textures per season in
  `peyzaj`, yarn in `psikolog` (`iplik.py`), eight dyed versions of one hair photo in `kuafor` (`ton-N.webp`, order of `TONES`), furniture in `nakliyat`, figs in `incir`, mats in `spor`,
  cup and foam in `kafe`. Scripts are in `araclar/gorsel` (one-off versions in `ornek/`, paths inside need adjusting).
- **Café menu (`masa.html`).** The table stays visible and shrinks while scrolling on phones and tablets. `python3 araclar/masa-paket/kur.py` builds the stand-alone
  package for a café (settings in its `ayar.js`); run it again after changing `masa.html`.
- **Health and law samples.** No fee, discount or "ücretsiz", no patient or client comments, no before/after pictures, no "uzman/en iyi" claims;
  health pages name an editor and show the last update date. Estate agents and hotels show a document number.
- **Sample design.** Every sample has its own palette, typeface and one signature interaction; no fake reviews or ratings, no emoji icons, no
  `hyphens:auto` on headings.
- **Client sites live in their own repos; make client changes there.** `luna.html` → lunabijuteri.com (`emreyukseltr/lunabijuteri`),
  `zeynep_alkoc.html` → zeynepalkoc.av.tr (`emreyukseltr/zeynepalkoc`, CRLF line endings, preserve them), `tarhan.html` →
  tarhangida.com (`emreyukseltr/tarhangida`): here they are only redirects. Never handle or store a client's panel token.
- **This repo and this file are public.** No client details, prices, payments, contact data, prospect names or sales notes here.
  `_config.yml` keeps `CLAUDE.md`, `araclar/` and changelogs off the website, but the repo itself can still be read by anyone.

## Workflow

- **Start of every session:** read the private notes in the owner's Teklif Defteri artifact
  (https://claude.ai/artifact/Pyk8zdrZEnmW6h4y75F1Wn, collection `notes`: docs `handover` and `kurallar`) with ArtifactData
  before answering. They hold open jobs, client context and the sales rules; never ask the owner to repeat them, and keep them
  updated there (never in this public repo) when a job moves forward.
- **Before writing any offer** read `notes/kurallar`; every approved offer is logged in the same artifact (collection `outreach`).
- Develop on the working branch, then fast-forward `main` (the owner approved direct publishing).
- Talk to the owner in Turkish. When writing messages in another language for them, always add a
  Turkish translation below.
