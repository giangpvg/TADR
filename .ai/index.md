# Project Index
_Last updated: 2026-12-08 | Agent: Codex_

**Project:** B1 Thuy Loi Exam Prep Local Clone — Local static web application cloned from `b1-thuyloi-new.dingschoolz.workers.dev`.
**Stack:** HTML5, Vanilla JS, Tailwind CSS (CDN), Local MP3 Audio Assets

## Now
→ Feature: Friendship Intro Gate | Status: Done
→ Details: current.md

## Links
- overview.md — architecture, stack, conventions
- changelog.md — full change history
- features/ — archived feature files

## Must know
- Entire application logic, quiz questions, and `APP_DATA.listening_practice` dataset are self-contained inside `./index.html`.
- Listening audio tracks are served locally from `./01_De_Thi_Mau_Chuan_B1/Audio_Sample_Test/` and `./02_Luyen_Nghe_Audio_KET/KET_{5,6,7}/`.
- Cropped Part 1 question images are located in `./assets/listening-practice/`.
- Full Cambridge KET 5–7 listening runner supports Picture Choice (P1), Matching (P2), and Multiple Choice (P3) with immediate feedback, detailed Vietnamese explanations, `localStorage` persistence, and synchronized audio playback.
- Theme uses white navigation and audio controls, a pale gray canvas, and a restrained blue accent.
- A “Test tiếp theo” button below Part 3 advances through all 12 KET tests, preserves answers, pauses audio, and returns to Part 1; KET 7 Test 4 is the final test.
- Section-wide reset controls clear Listening (12 KET tests and the current mock exam), Writing (69 transformations plus all letter drafts), or Reading (25 signs), immediately without confirmation, with isolated storage updates.
- “Thi thử Nghe (15 câu)” randomizes five Part 1 questions; Parts 2–3 independently select a source Test and retain each original five-question block. The current exam is saved separately in `tadr_listening_mock`; answers appear only after submission.

- `index.html` opens the approved `intro-demo.html` gate first. “Có chứ!” then “Vào web ôn B1” reveals the study app; reload asks again. See `docs/features/friendship-intro.md`.
