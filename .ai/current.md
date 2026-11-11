# Current Feature: KET 5–7 Listening Practice Engine (12 Tests, 36 Parts, 180 Questions)
_Last updated: 2026-11-11 | Agent: Antigravity_

**Status:** Done

## Goal
Integrate full Cambridge KET 5–7 listening practice (12 tests, 3 parts each, total 36 parts and 180 questions) directly into the "Luyện nghe" section of the B1 Thủy Lợi web app.
**User Flow:** Chọn bộ KET (5, 6, 7) → Chọn Test (1, 2, 3, 4) → Chọn Part (1, 2, 3) → Nghe và trả lời → Nộp bài → Xem điểm & giải thích chi tiết → Làm lại.

## Approach
- **Document Matrix & Asset Preparation:**
  - Audited all 36 audio tracks (`./02_Luyen_Nghe_Audio_KET/KET_{5,6,7}/`) and three original Cambridge PDFs (`./B1_Listening Practice Exercises_Gửi SV/`).
  - Cropped all Part 1 question pictures into high-resolution strips (`assets/listening-practice/{ket5_test1...ket7_test4}/q{1..5}.png` and `example.png`).
  - Audited and verified all answer keys against original Cambridge transcripts and audio recordings, correcting errors present in raw answer sheets (e.g. KET 5 T3 P2, KET 6 T1 P2/P3, KET 6 T2 P2/P3, KET 7 T3 P2/P3).
- **Interactive Practice Runner:**
  - Injected `#ketPracticeContainer` with interactive KET selector (5/6/7), Test selector (1/2/3/4), Part selector tabs (Part 1 Chọn Tranh, Part 2 Nối Thông Tin, Part 3 Trắc Nghiệm), real-time progress bar, audio banner, direct `#page=` PDF link, and image lightbox modal.
  - Implemented 3 specialized question interaction engines:
    1. Part 1 (Picture Choice): High-resolution cropped image strip with click-to-zoom modal, A/B/C buttons.
    2. Part 2 (Matching): Visual reference options card A–H with pill selector buttons.
    3. Part 3 (Multiple Choice): Card-based 3-option multiple choice selection.
  - State persistence in `localStorage` (`tadr_listening_practice`) with submission scoring, answer evaluation, detailed Vietnamese explanations, and confirmed reset.
  - Integrated with bottom sticky audio player via `openKetPracticePart(ket, test, part)`.

## Todo
- [x] Extract and verify cross-reference matrix for all 36 parts.
- [x] Crop and store all Part 1 question images for KET 5, 6, 7.
- [x] Verify all 180 question texts, options, answer keys, and explanations.
- [x] Build comprehensive dataset (`complete_listening_practice.json`) with all 36 parts.
- [x] Inject complete dataset and wire up KET 6 & 7 quick-launch buttons in `./index.html`.
- [x] Validate JavaScript syntax and test with headless Chrome Playwright across all 36 parts (desktop & mobile).
- [x] Zero console errors verified.

## Key Files
- `./index.html` — Main SPA containing full 36-part dataset (`APP_DATA.listening_practice`), runner UI, and logic
- `./assets/listening-practice/` — 72 cropped question images (12 tests × [example + 5 questions])
- `./B1_Listening Practice Exercises_Gửi SV/` — Original B1 listening practice PDFs
- `./02_Luyen_Nghe_Audio_KET/` — 36 Cambridge KET 5–7 audio tracks
