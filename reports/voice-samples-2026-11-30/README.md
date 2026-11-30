# 목소리 샘플 2026-11-30 (오너 지시: 악어·거북이 귀엽게, 서로 안 겹치게, 나레이션 유지)
| 역할 | 파일 | 기본 목소리 | 후처리 | 중간 음높이 |
|---|---|---|---|---|
| narrator | narrator.mp3 | Jessica (그대로) | 없음 | ~225 Hz |
| croco (이전) | croco_raw.mp3 | Laura | 없음 | ~246 Hz (나레이션과 겹침) |
| **croco (새)** | croco_cute.mp3 | Laura | +3 반음, 포먼트 유지 | ~291 Hz |
| pebble (이전) | pebble_raw.mp3 | Sarah | 없음 | ~232 Hz (나레이션과 겹침) |
| **pebble (새)** | pebble_cute.mp3 | Sarah | +7 반음, 조금 느리고 부드럽게 | ~340 Hz |

다음 V2 실행부터 plans/state.json `voices.<role>.post_fx` 적용 (tools: reports/tools-2026-11-30/tts.py).
