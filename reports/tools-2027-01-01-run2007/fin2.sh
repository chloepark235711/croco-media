# fin2.sh 01|02 gain : one pass at a fixed gain (after fin.sh), measure, sheet
S=$(cd $(dirname $0)/..; pwd); EP=20270102-$1; F=$S/final-$EP.mp4
python3 $S/tools/edit.py $EP $F $2 >/dev/null
echo $EP $(ffmpeg -nostats -i $F -af ebur128=peak=true -f null - 2>&1 | grep -E "^ +(I:|Peak:)")
ffmpeg -v error -y -i $F -vf "fps=2,scale=216:-1,tile=9x3" -frames:v 1 $S/sheet-$1.png
