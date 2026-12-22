# sheet.sh name : 2fps grid + mouth-zoom grid
cd "$(dirname "$0")/../clips"
ffmpeg -v error -y -i $1.mp4 -vf "fps=2,scale=400:-1,tile=4x2" -frames:v 1 $1.png
