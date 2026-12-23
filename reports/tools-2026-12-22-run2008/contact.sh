# contact.sh 01 "t1..t5" "mouth crop" tm out
S=$(cd $(dirname $0)/..; pwd); F=$S/final-20261223-$1.mp4; k=0; T=$(mktemp -d)
for t in $2; do ffmpeg -v error -y -ss $t -i $F -frames:v 1 -vf scale=360:640 $T/$k.png; k=$((k+1)); done
ffmpeg -v error -y -ss $4 -i $F -frames:v 1 -vf "crop=$3,scale=360:640:force_original_aspect_ratio=decrease,pad=360:640:-1:-1" $T/5.png
ffmpeg -v error -y -i $T/%d.png -vf tile=6x1 -frames:v 1 $5
