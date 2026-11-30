#!/bin/bash
python3 SCRATCH/tools/ep.py $1 $2 $(cat SCRATCH/refs) > SCRATCH/body-$1-$2.json
curl -sS -m 60 -X POST https://api.higgsfield.ai/kling-video/v4.0/reference-to-video -H 'Content-Type: application/json' --data @SCRATCH/body-$1-$2.json -w '\nHTTP %{http_code}\n'
