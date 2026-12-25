# fin.sh 01|02 : two-pass loudness, then frame sheet
S=$(cd $(dirname $0)/..; pwd); EP=20261225-$1; F=$S/final-$EP.mp4
python3 $S/tools/edit.py $EP $F 0 >/dev/null
L=$(ffmpeg -nostats -i $F -af ebur128 -f null - 2>&1 | grep "I:" | tail -1 | awk '{print $2}')
G=$(python3 -c "print(round(-14-($L),2))"); python3 $S/tools/edit.py $EP $F $G >/dev/null
echo $EP pre $L gain $G; ffmpeg -nostats -i $F -af ebur128=peak=true -f null - 2>&1 | grep -E "^ +(I:|Peak:)"
ffmpeg -v error -y -i $F -vf "fps=2,scale=216:-1,tile=9x3" -frames:v 1 $S/sheet-$1.png; ffprobe -v error -show_entries format=duration -of csv=p=0 $F
