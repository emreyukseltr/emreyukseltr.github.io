cd /tmp/ey/arc
while pgrep -f planlar.sh >/dev/null; do sleep 2; done
for v in "tadim 11" "tepsi 11" "tadim 01" "tepsi 00" "tepsi 10" "tepsi 01"; do for l in taban taban,mum taban,neon; do set -- $v; f=is/masa-$1$2-${l//,/_}.npy; [ -f $f ] || nice -n 5 /tmp/ey/bpyenv/bin/python masa.py $1 $2 $l 30 1200 2>&1 | tail -n 1; done; done
for t in dogum yil ev; do [ -f is/masa-tadim11-$t.npy ] || nice -n 5 /tmp/ey/bpyenv/bin/python masa.py tadim 11 $t 24 1200 2>&1 | tail -n 1; done
