# vd.sh girdi cikti-kok basla sure "d-filtre" "m-filtre" [crf]
i=$1;o=$2;s=$3;t=$4;c=${7:-29}
ffmpeg -v error -y -ss $s -t $t -i "$i" -an -vf "$5" -c:v libx264 -preset slow -crf $c -pix_fmt yuv420p -movflags +faststart $o.mp4 &
ffmpeg -v error -y -ss $s -t $t -i "$i" -an -vf "$6" -c:v libx264 -preset slow -crf $c -pix_fmt yuv420p -movflags +faststart $o-m.mp4 &
wait
ffmpeg -v error -y -i $o.mp4 -frames:v 1 -c:v libwebp -quality 76 $o.webp; ffmpeg -v error -y -i $o-m.mp4 -frames:v 1 -c:v libwebp -quality 74 $o-m.webp; ls -la $o* | awk '{print $5,$9}'
