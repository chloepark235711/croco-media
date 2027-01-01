# mouth.sh name crop(w:h:x:y fractions of iw/ih) : 2fps mouth zoom
cd "$(dirname "$0")/../clips"; IFS=: read w h x y <<<"$2"
ffmpeg -v error -y -i $1.mp4 -vf "crop=iw*$w:ih*$h:iw*$x:ih*$y,fps=2,scale=600:-1,tile=2x4" -frames:v 1 $1-m.png
