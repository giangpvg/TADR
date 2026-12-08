# Project Overview
_Last updated: 2026-12-08 | Agent: Codex_

## Purpose
Local clone of the "Nền Tảng Ôn Thi Chuẩn Đầu Ra B1 ĐHCQ — Đại Học Thủy Lợi" web platform so the user can study, practice listening/reading/writing/speaking, and take mock exams locally.

## Stack
- Frontend: Single-Page Application in `./index.html` (HTML5, Vanilla JavaScript, Tailwind CSS via CDN, Google Fonts).
- State Management: Browser `localStorage` for progress, answers, custom vocabulary cards, and exam history.
- Audio Assets: 39 static `.mp3` files organized in `./01_De_Thi_Mau_Chuan_B1/` and `./02_Luyen_Nghe_Audio_KET/`.

## Architecture
- `./index.html`: Contains all 15+ platform views, embedded `APP_DATA` JSON object, audio player engine, and mock exam grading logic. Initially hides the study UI behind the friendship intro.
- `./intro-demo.html`: Approved standalone intro, embedded in a full-screen iframe by `index.html` to isolate its styles. Correct-answer entry uses `postMessage` to reveal the app; sender window and origin are checked. Both HTML files must be deployed together. Reload displays the intro again, with no gate persistence or study-storage changes.
- `./01_De_Thi_Mau_Chuan_B1/Audio_Sample_Test/`: 3 MP3 tracks for the official B1 sample listening test.
- `./02_Luyen_Nghe_Audio_KET/KET_5/`, `KET_6/`, `KET_7/`: 36 MP3 tracks (4 tests × 3 parts per book).

## Conventions
- Maintain the light theme in `./index.html`: shared `primaryPalette` for blue accents, semantic status colors in Tailwind config, and CSS variables for navigation and focus styling.
- Keep relative paths intact matching `./index.html` audio track references.
- Serve over HTTP (`./start.sh`) so `fetch()` audio blob caching works without `file://` CORS restrictions.

## Dev environment
- Run locally: `./start.sh` (or `python3 -m http.server 8000`)

