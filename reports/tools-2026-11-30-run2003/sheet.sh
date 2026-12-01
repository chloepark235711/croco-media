# $1 clip  $2 out.png : 2fps tiled frames
ffmpeg -v error -y -i $1 -vf "fps=2,scale=270:-1,tile=4x2" -frames:v 1 $2
