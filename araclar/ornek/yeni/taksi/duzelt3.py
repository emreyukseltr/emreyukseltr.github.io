import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
s = open('betik.js', encoding='utf-8').read()
a = "/* mesaj işletmeye her zaman Türkçe gider */"
assert s.count(a) == 1
s = s.replace(a, """/* klavyeyle her basış bir kilometre */
kmE.addEventListener('keydown',function(e){var d={ArrowRight:1,ArrowUp:1,ArrowLeft:-1,ArrowDown:-1,PageUp:10,PageDown:-10}[e.key];if(!d)return;e.preventDefault();kmE.value=kmV(Math.max(1,Math.min(180,S.k+d)));kmE.dispatchEvent(new Event('input',{bubbles:true}))});
""" + a)
open('betik.js', 'w', encoding='utf-8').write(s)
print('tamam')
