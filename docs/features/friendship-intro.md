# Friendship intro

Opening `index.html` first shows the approved friendship question from `intro-demo.html`.
Choose “Có chứ!” and then “Vào web ôn B1” to reveal the study app in the same page.
Wrong answers show teasing feedback and can be retried. Replay returns to the question.
Reloading the main page displays the intro again; saved study progress remains intact.

## Integration

- The main page embeds the intro in a full-screen iframe, preserving the approved design and isolating CSS.
- `#studyApp` starts hidden and inert; global study keyboard shortcuts stay inactive while the gate is open.
- Only entry from the successful-answer panel sends `tadr:intro-complete`. The parent verifies the sender window and origin before revealing the study UI.
- Entry removes the iframe, restores page scrolling, and focuses `#mainContentArea`.
- No intro completion flag is saved. The gate is a playful interaction, not authentication.
- Deploy `index.html` and `intro-demo.html` together. The latter can still be opened separately as a preview.

## Validation

Run `python3 -m unittest discover -s tests -v` with Playwright and an available Chrome/Chromium browser.

`tests/test_intro_gate.py` covers wrong/correct answers, replay, keyboard entry, app isolation, ignored messages from other windows, mobile design, reload, and saved-answer preservation.
`tests/test_listening_mock.py` exercises the intro before the existing four Listening mock regression checks and after page reloads.
The application question dataset is unchanged.
