# 목소리 샘플 2026-11-30 (오너 지시: 악어·거북이 귀엽게, 서로 안 겹치게, 나레이션 유지)
| 역할 | 파일 | 기본 목소리 | 후처리 | 중간 음높이 |
|---|---|---|---|---|
| narrator | narrator.mp3 | Jessica (그대로) | 없음 | ~225 Hz |
| croco (이전) | croco_raw.mp3 | Laura | 없음 | ~246 Hz (나레이션과 겹침) |
| **croco (새)** | croco_cute.mp3 | Laura | +3 반음, 포먼트 유지 | ~291 Hz |
| pebble (이전) | pebble_raw.mp3 | Sarah | 없음 | ~232 Hz (나레이션과 겹침) |
| **pebble (새)** | pebble_cute.mp3 | Sarah | +7 반음, 조금 느리고 부드럽게 | ~340 Hz |

다음 V2 실행부터 plans/state.json `voices.<role>.post_fx` 적용 (tools: reports/tools-2026-11-30/tts.py).

## v2 (오너 2차 지시: 크로코 더 남자아이, 페블 기계음 제거) — 현재 적용
| 역할 | 파일 | 기본 목소리 | 처리 | 음높이 |
|---|---|---|---|---|
| **croco (적용)** | v2/croco_will.mp3 | Will (남성 기본) | 음색+음높이 올림 → 어린 남자아이 | ~271 Hz |
| croco 대안 | v2/croco_liam.mp3 | Liam | 같은 방식, 더 높고 활발 | ~308 Hz |
| **pebble (적용)** | v2/pebble_sarah.mp3 | Sarah | +5반음만, 포먼트 유지, 고품질 (기계음 원인이던 포먼트 이동·로우패스 제거) | ~302 Hz |
| pebble 대안 | v2/pebble_laura.mp3 | Laura | +3반음, 고품질 | ~258 Hz |
