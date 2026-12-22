import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
s = open('stil.css', encoding='utf-8').read()
L = [
    (".ara svg{width:20px;height:20px;", ".ara,.dl{flex:none}.ara svg{flex:none;width:20px;height:20px;"),
    (".nere span{display:flex;align-items:baseline;", ".nere span{display:flex;align-items:center;"),
    ("@media(max-width:389px){.nere span{", "@media(max-width:389px){.ust{gap:8px}.nere span{"),
]
for a, b in L:
    assert s.count(a) == 1, (s.count(a), a)
    s = s.replace(a, b)
open('stil.css', 'w', encoding='utf-8').write(s)
print('tamam')
