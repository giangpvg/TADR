# Current Work: Friendship Intro Gate
_Last updated: 2026-12-08 | Agent: Codex_

**Status:** Done — approved design integrated into the main web app.

## Goal and approach
- A playful opening question: “Linh và Hương có nói xấu nhau không?” User confirmed “Có chứ!” as the correct answer.
- `intro-demo.html` contains all markup, styles, CSS illustrations, and JavaScript with no external dependencies.
- Cream dotted-paper background, pink accents, friendship illustrations, and a ticket-style question card; desktop split layout and stacked mobile layout.
- User rejected the compact revision and requested the original design back. Original layout and spacing from `cd98af2` remain active. The question wraps naturally into two desktop lines. Latest request hides only the avatar name captions with `visibility:hidden`, preserving their layout space and all illustration positions and dimensions.
- Desktop left intro group is shifted upward by 24px with a scoped transform; its typography and internal spacing remain unchanged. Mobile layout keeps its existing position.
- Removed the top-right “BẢN DEMO” badge and its unused CSS at user request.
- Increased the card footer progress/instruction text from 10px to 12px and the below-card note from 11px to 13px; mobile uses 11px and 12px respectively.
- Wrong choices show rotating teasing feedback and allow retries. Correct choice reveals success, decorative confetti, entry, and replay. Embedded entry posts a completion message to the parent; standalone preview retains its `./index.html` link.
- `index.html` displays the approved intro in a full-screen iframe. `#studyApp` is hidden and inert until the frame sends the completion message; the parent checks sender window and origin, reveals the app, removes the frame, restores scrolling, and focuses the main content. App keyboard shortcuts ignore input while gated.
- Reload resets the gate. Intro completion is not persisted and does not alter study data. This is a playful client-side gate, not authentication.

## Validation and next steps
- [x] Verified wrong/correct answers, repeated wrong feedback, keyboard activation/focus, replay/reload, destination link, reduced motion, and no JavaScript errors using Playwright with installed Chrome.
- [x] Checked no horizontal overflow at 320/390/768/1024/1440 px and reviewed desktop/mobile screenshots under ignored `scratch/intro-demo-*.png`.
- [x] Compact revision was tested across 21 viewport sizes, then reverted at user request. Confirmed restored HTML is byte-for-byte identical to the original tested demo in `cd98af2`.
- [x] Latest question-only edit: verified two desktop lines, no question overflow at 320/390/768/1024/1440 px, and retained wrong/correct answer behavior.
- [x] User approved the design; integrated it into `index.html` and adapted all existing Listening mock browser checks to pass through the intro after loading/reloading.
- [x] Three new integration checks and all four Listening mock regression checks pass; reviewed integrated desktop/mobile screenshots and verified the embedded APP_DATA is unchanged.
- [x] Usage and test command documented in `docs/features/friendship-intro.md`.
- Existing `viet_lai_cau.md` edits were present before this task and are unrelated.

---

# Current Feature: KET 5–7 Listening Practice & Randomized Mock Exam
_Last updated: 2026-11-14 | Agent: Codex_

**Status:** Done

## Goal
Integrate full Cambridge KET 5–7 listening practice (12 tests, 3 parts each, total 36 parts and 180 questions) directly into the "Luyện nghe" section of the B1 Thủy Lợi web app.
**User Flow:** Chọn bộ KET (5, 6, 7) → Chọn Test (1, 2, 3, 4) → Hiển thị cả 3 Part (Part 1, 2, 3) nối tiếp nhau liên tục trên cùng trang → Nghe audio độc lập theo Part, trả lời câu hỏi và nhận kết quả/giải thích ngay lập tức → Xem tổng điểm 15 câu ở footer → Làm lại hoặc chuyển sang Test tiếp theo.

## Approach
- **Listening mock exam (2026-11-14):**
  - Added `listening_mock` navigation under Kiểm tra and a shortcut from Luyện nghe. Each exam has three Parts of five questions; no audio was added, as requested.
  - Latest user requirement: only Part 1 samples individual questions across the 60-question pool. Parts 2 and 3 independently select a KET Test and retain the original five-question order within each Part.
  - A new exam excludes the immediately previous Part 1 questions and the previous source Test of each corresponding Part 2/3. Source questions, pictures, answers, and matching options remain unchanged.
  - `state.listeningMock` stores source `questionIds`, editable `answers`, and `submitted`, persisted independently under `tadr_listening_mock`. Switching views or reloading preserves the current exam.
  - Correctness/score/explanations appear only after submission. Submission locks answers and shows total score out of 15, per-Part scores, wrong answers, and blanks; new exams and submission do not prompt for confirmation.
  - Reset toàn bộ phần Nghe also clears the mock session; practice Part/Test resets remain scoped to practice. The existing 75-minute exam and its history remain separate.
  - Four browser regression checks in `tests/test_listening_mock.py` pass, covering 20 generations, source consistency, editing/persistence, mixed/all-correct/blank scores, submission locking, reset isolation, and mobile layout. Desktop/mobile screenshots reviewed; JavaScript syntax and source-data preservation verified.
  - Part 2/3 source draws are independent and may coincide by chance. Saved exams remain unchanged; creating a new exam uses the revised sampling. Seeded regression sampling verifies separate sources and no per-Part repetition from the previous exam.
  - Feature specification and test command: `docs/features/listening-mock.md`.
- **Section-wide resets (2026-11-14):**
  - The per-Test “Làm lại toàn bộ Test” button now smoothly scrolls to the page top after clearing the selected test, without confirmation; verified on KET 5/6 desktop and KET 7 mobile while retaining other tests.
  - Added reset controls to the Listening, Reading, sentence-transformation, and letter-writing headers; both Writing screens use the same reset action.
  - `resetListeningPractice()` clears all 36 KET parts across 12 tests and the current mock session, pauses audio, and returns to KET 5 Test 1 Part 1.
  - `resetWritingPractice()` clears all 69 transformation answers and numbered letter-draft storage keys, resets the category filter, and refreshes the first letter topic/editor/word count.
  - `resetReadingPractice()` clears all 25 sign answers across all five tests and resets the reading filter. Writing/Reading resets refresh global progress and dashboard statistics.
  - Each section-wide action resets immediately without confirmation and shows a success toast (updated per user request on 2026-11-14). Existing per-Part/per-Test Listening resets retain their immediate behavior. Other sections, vocabulary, schedule, flashcards, and exam history remain intact.
  - Verified immediate resets with zero dialogs from Listening, Reading, and both Writing entry points, persistence after reload, cross-section isolation, and JavaScript syntax/runtime in Playwright. Earlier full-data checks also covered filters, all 10 letter drafts, and desktop/mobile controls.
- **Next-test navigation (2026-11-13):**
  - Added a “Test tiếp theo” button in the footer after Part 3, available without requiring all questions to be answered; its label identifies the destination KET and Test.
  - `getNextKetTest()` resolves the next test (1–4 within KET 5–7); `goToNextKetTest()` pauses current audio, updates the selection, renders, and scrolls/focuses Part 1 while preserving all saved answers.
  - Test 4 advances to Test 1 of the next KET; KET 7 Test 4 shows a final-test notice instead of a next button.
  - Footer actions stack on mobile and wrap on narrower screens. Verified all 11 transitions, audio pause, saved-answer preservation/reload, final-test behavior, unchanged question data, JavaScript syntax/runtime, and incomplete/complete footer layouts at 390/768/1024/1366 px in Playwright.
- **KET 5 answer-key audit (2026-11-13):**
  - Compared Tests 1–4, Parts 1–3 with user-provided answer images: all 60 answers already matched, with zero mismatches in every test; no application-data changes were needed.
  - Verified all 180 practice answers and answer-modal entries across KET 5–7 against the supplied keys.
  - Verified KET 5 scores of 15/15 for all four tests, score persistence after reload, and all KET 5–7 answer-modal content in Playwright; no JavaScript runtime errors.
- **KET 7 answer-key update (2026-11-13):**
  - Compared all 60 questions in Tests 1–4, Parts 1–3 against user-provided answer images; found four mismatches (Test 1: 0, Test 2: 3, Test 3: 1, Test 4: 0).
  - Corrected Test 2 Part 3 questions 12 (A → B), 13 (C → B), 14 (B → A), and Test 3 Part 3 question 15 (A → B) in the practice dataset and `listening_keys` answer modal.
  - Replaced the four conflicting explanations with descriptions of the correct options, without retaining conflicting dialogue quotations.
  - Verified all 60 answers, wrong/correct feedback for the four corrections, 15/15 scores for all tests, persistence after reload, desktop/mobile answer-modal content, and JavaScript syntax/runtime using Playwright.
- **KET 6 answer-key update (2026-11-13):**
  - User-provided answer images are the source of truth for KET 6 Tests 1–4, Parts 1–3 only.
  - Corrected Test 1 Part 1 questions 1/2/4/5 to A/C/C/C and Test 2 Part 1 questions 2/3/4 to B/B/B in both the practice dataset and `listening_keys` answer modal.
  - Replaced the seven conflicting explanations with descriptions of the correct pictures; Parts 2–3 and Tests 3–4 already matched.
  - Verified all 60 answers, wrong/correct feedback for changed questions, 15/15 scores for all four tests, persistence after reload, and answer-modal content on desktop/mobile using Playwright; no JavaScript runtime errors.
- **Document Matrix & Asset Preparation:**
  - Audited all 36 audio tracks (`./02_Luyen_Nghe_Audio_KET/KET_{5,6,7}/`) and three original Cambridge PDFs (`./B1_Listening Practice Exercises_Gửi SV/`).
  - Cropped all Part 1 question pictures into high-resolution strips (`assets/listening-practice/{ket5_test1...ket7_test4}/q{1..5}.png` and `example.png`).
  - Audited and verified all answer keys against original Cambridge transcripts and audio recordings, correcting errors present in raw answer sheets (e.g. KET 5 T3 P2, KET 6 T1 P2/P3, KET 6 T2 P2/P3, KET 7 T3 P2/P3).
- **Continuous 3-Part Layout & Dedicated Controls:**
  - Thay vì bắt người dùng phải click từng tab Part 1, Part 2, Part 3 để làm riêng rẽ, mỗi Test (1–4) của KET 5, 6, 7 giờ đây hiển thị **cả 3 Part nối tiếp nhau** liên tục trên cùng 1 trang (tổng cộng 15 câu: Câu 1–5 Part 1, Câu 6–10 Part 2, Câu 11–15 Part 3).
  - **Header độc lập cho từng Part:**
    - Nút phát/tạm dừng Audio riêng cho từng Part (`[ ▶ Nghe Audio Part X ]` / `[ ⏸ Tạm dừng audio ]`) đồng bộ 2 chiều với sticky player chân trang.
    - Link trực tiếp tới trang PDF đề gốc tương ứng của từng Part (`[ 📄 PDF Part X ]`).
    - Nút làm lại nhanh riêng từng Part (`↺`).
    - Badge tiến độ tức thời của từng Part (`✓ Đã làm: X/5` / `Đang làm: X/5`).
  - **Quick Jump Navigation Tabs (`#ketPartTabs`):**
    - 3 nút phía trên đóng vai trò thanh điều hướng cuộn nhanh (Anchor Jump) tới `#ketPartSection-1`, `#ketPartSection-2`, `#ketPartSection-3`.
  - **Tương tác làm bài Practice Mode tức thì:**
    - `answerKetQuestion(qId, choice)` trích xuất `partKey` chính xác từ tiền tố của `qId` (`qId.replace(/_q\d+$/, '')`), lưu vào `localStorage`.
    - Part 1 (Picture Choice): Tranh nét căng không bị badge che, bấm A/B/C hiện đúng/sai và giải thích ngay.
    - Part 2 (Matching 2 cột chuẩn Cambridge): Cột trái 6–10 kèm Example 0, cột phải danh sách A–H; chọn là biết kết quả ngay.
    - Part 3 (Multiple Choice): Câu hỏi 11–15 với 3 lựa chọn A/B/C; chọn là phản hồi ngay.
  - **Footer tổng thể 15 câu:**
    - Hiển thị tổng số câu đã làm và tổng số câu đúng của toàn bộ Test (`Tiến độ Test: X/15 câu · Y câu đúng`).
    - Thanh progress bar trực quan 15 câu.
    - Nút `Làm lại toàn bộ Test` và nút `↺` ở từng Part: bấm là xóa sạch dữ liệu và làm lại ngay lập tức (không hiển thị confirm popup).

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
