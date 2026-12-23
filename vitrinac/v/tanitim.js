const f = document.getElementById('ac'), v = document.getElementById('vitrin'), t = document.getElementById('tabela'), bos = t.textContent;
const yaz = () => { t.textContent = f.ad.value.trim() || bos; v.dataset.renk = f.renk.value; };
f.addEventListener('input', yaz); yaz();
