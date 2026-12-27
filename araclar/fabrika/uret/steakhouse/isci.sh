while pgrep -f "klein.py i[23].json" >/dev/null; do sleep 1; done
while [ ! -e dur ]; do f=$(ls q | head -1); [ -z "$f" ] && { sleep 1; continue; }; mv q/$f qb/$f; /tmp/ey/mm/root/envs/t/bin/python /tmp/ey/mm/klein.py qb/$f >> oq.txt 2>&1; done
