# WKU-CPS2390-26Fall

**Wenzhou-Kean University · CPS2390 · Qixia Zhang · Fall 2026 (26Fall)**

[Practice online](https://wangzeyu2006729-beep.github.io/WKU-CPS2390-26Fall/) · Other courses: [MATH3700](https://wangzeyu2006729-beep.github.io/WKU-MATH3700-26Fall/) · [CPS2232](https://wangzeyu2006729-beep.github.io/WKU-CPS2232-26Fall/)

497 questions from the Chapters 1–9 TestBank, Assignments 1–6, Problem Sets 1–4, and two midterm review exercises. TestBank Chapters 1–7 include Chinese question meanings. Chapters 1–5 include detailed Chinese explanations and analysis for all 458 TF/MC alternatives. This is one of the repository owner's Fall 2026 courses at WKU. All three course sites use a compact dark interface and independent browser progress.

![Practice interface](docs/preview.png)

## Course information

| Field | Details |
|---|---|
| University | Wenzhou-Kean University (WKU) |
| Course | CPS2390 |
| Instructor | Qixia Zhang |
| Semester | Fall 2026 (26Fall) |

Use the course selector at the top to switch between MATH3700, CPS2390 and CPS2232. Questions are in English; controls and supplementary study notes are in Chinese. This is an independent revision aid, not an official university site or a statement of instructor endorsement.

## Chinese meaning and course navigation

Click **查看中文释义** below a question to expand its Chinese meaning, including all choices. Click again to collapse it. Formulas and code identifiers remain intact; fill questions retain blanks. This does not reveal an answer or change grading. The per-question expansion state survives refresh, and search accepts Chinese keywords.

The course name opens a compact dark course panel with the current course marked. Use arrow keys or Tab to move, Enter to follow a course, and Escape or an outside click to dismiss. Each course page retains its own independent learning records.

Use the source selector to practice a single Assignment, Problem Set, or original TestBank chapter. Under **Assignment**, select **期中讲评** to practice MT-02 (decoding and a summation loop) and MT-03 (PC, IR, MAR, MDR, and register trace). MT-03 uses ten blanks reconstructed from the classroom review table. The course chapter selector filters by the topics in the lecture slides. Written questions support drafts, bookmarks, and completion tracking. Submitting a written question marks it complete and immediately displays the reference answer. You can then self-assess. All 91 written questions have reference answers, including Assignments 1–6.

## Coverage

| TestBank chapter | Topic in the 2nd edition | True/false | Multiple choice | Fill in the blanks | Total |
|---|---|---:|---:|---:|---:|
| 1 | Computer systems | 15 | 10 | 20 | 45 |
| 2 | Data representations and operations | 15 | 15 | 22 | 52 |
| 3 | Digital logic | 15 | 14 | 20 | 49 |
| 4 | The von Neumann model | 18 | 19 | 14 | 51 |
| 5 | LC-3 ISA | 15 | 19 | 13 | 47 |
| 6 | Programming and debugging | 12 | 6 | 12 | 30 |
| 7 | LC-3 assembly language | 20 | 10 | 10 | 40 |
| 8 | Input and output | 14 | 14 | 17 | 45 |
| 9 | TRAP and subroutines | 14 | 14 | 19 | 47 |
| **TestBank total** | | **138** | **121** | **147** | **406** |

| Written source | Questions in each set | Total |
|---|---|---:|
| Assignment | Assignments 1–6 have 6 each, plus Midterm Problems 2 and 3 | 38 |
| Problem Sets 1–4 | 20, 11, 14, 8 | 53 |
| **All sources** | **406 TestBank + 91 written** | **497** |

Counts use one card per numbered question and retain subparts within the card. The alarm-clock question moved from PS1-16 to PS2-01, so both source entries remain findable and PS1-16 links to PS2-01 for the solution.

The source selector uses the TestBank's original 2nd-edition numbering. Course Chapter 8 covers subroutines and data structures such as stacks. Course Chapter 9 covers I/O, including the 2nd-edition TestBank Chapter 8 and the TRAP material from TestBank Chapter 9. The TestBank keys follow the 2nd edition, including its TRAP convention. Course assignments and problem sets use the lecture model where applicable.

## LC-3 answer templates

Open **LC-3 作答规范** for instruction forms, effective-address calculations, execution traces, and assembly notation. Related questions show the same decoding, trace, or assembly answer template in the question card. Written questions can insert the applicable templates into an empty draft. All 85 related questions use the applicable layouts in their worked references. Original TestBank grading keys and supplied Problem Set solutions remain available. The maintained answer sheet is [sources/reference-answers.md](sources/reference-answers.md).

## Practice controls

- Combine chapter and question-type filters with sequential, random, incorrect-answer, or bookmarked practice.
- Labels preserve chapter, type, and original number: `C1-TF01`, `C1-MC01`, `C1-FB01`. Search a complete label or keyword; a bare number searches the internal sequential ID.
- True/false and multiple choice are graded strictly against the original supplied TestBank keys. Original stems, options and machine code are retained, including questions with up to seven options. Chapters 1–5 include Chinese explanations for every alternative and notes on conceptual caveats.
- Fill questions offer an optional input for each blank. Reveal the original reference answers, compare your response, then choose **答对了** or **需巩固**. Revealing alone does not count as completion; self-assessment avoids rejecting equivalent terms.
- Keyboard: `1`–`7` or `A`–`G` select; `Enter` confirms; arrow keys navigate; `S` bookmarks. Enter in a fill field reveals its reference answers.

Incorrect-answer review collects the latest mistakes; a correct retry removes a question when the list is refreshed. Restarting hides solutions while retaining previous records. Clearing course progress requires confirmation.

## Source material and editorial notes

The supplied files are `chap01tq.doc` through `chap09tq.doc`, headed Patt/Patel, *Introduction to Computing Systems: From Bits and Gates to C and Beyond*, 2e. Qixia Zhang is the instructor identified by the repository owner, not the asserted author of the textbook bank.

- `sources/`: extracted source text and original-file SHA-256 hashes; the local Word documents remain unchanged.
- `source-audit.json`: per-file counts, types, and original numbers.
- `build.py`: parses all questions and removes inline fill answers while preserving contextual parentheses such as `a(n)`.

Chapter 2 repeats fill-question numbers 3 and 4; the second occurrences use `C2-FB03b` and `C2-FB04b`. Chapter 3 omits multiple-choice 11; Chapter 5 omits multiple-choice 17. No supplied question is dropped and no missing question is invented.

All 244 questions from Chapters 1–5 have Chinese explanations and all 458 TF/MC alternatives have individual notes. **The supplied TestBank is the grading authority**, as requested by the repository owner. Original wording, options, machine code and keys are retained for all 406 questions. The earlier editorial overrides have been removed. See [the source-answer policy and study notes](docs/answer-review.md).

`reviewed_answers.py` adds teaching notes only. Four source issues (C2-MC02, C3-TF15, C5-MC18 and C5-MC20) and 25 interpretation notes are disclosed separately; they never replace the source key or rewrite the question. `verify_content.py` checks exact source alignment and independently verifies calculations and program behavior for the conceptual notes. Hypothetical code discussed in an explanation is not the code displayed in the question.

## Progress and privacy

Records stay in the current browser's localStorage under `cps2390-testbank-v1`. There is no backend, account, tracking, or answer upload. Each other course uses its own key; switching courses or clearing one course does not clear the others.

Typed fill and written drafts, pending reference-answer reveals, self-assessment results, bookmarks, and position survive refresh. Existing submitted choices are regraded against the original TestBank keys; their attempts and history remain, and changed grades are explained on screen.

The repository rename changes the page path but keeps the same GitHub Pages hostname and storage key, so existing online records remain available in the same browser profile. Different devices, browsers, and profiles have independent records; tabs in one profile share them. There is no cross-device synchronization. Clearing browser data removes progress; private browsing may discard it on close. If storage is unavailable, practice remains usable for that session with a warning.

## Build and offline use

`index.html` embeds the full interface and question bank. Download it and open it to practice offline. Online and offline copies have separate browser storage; switching to the other online course requires an internet connection. The HTML also embeds the assigned questions, figures, and supplied Problem Set solutions.

Rebuild with Python 3, without third-party Python dependencies:

```bash
python3 build.py
python3 verify_content.py
```

`template.html` contains the interface; `questions.json` and `index.html` are generated outputs.

## Verification

Serve locally and use a disposable test browser profile; the functional checks clear that profile's progress:

```bash
python3 -m http.server 8000 --bind 127.0.0.1
npx --yes --package @playwright/cli playwright-cli -s=cps2390 open http://127.0.0.1:8000/index.html
npx --yes --package @playwright/cli playwright-cli -s=cps2390 run-code --filename verify-browser.js
npx --yes --package @playwright/cli playwright-cli -s=cps2390 run-code --filename verify-ui.js
npx --yes --package @playwright/cli playwright-cli -s=cps2390 run-code --filename verify-review.js
npx --yes --package @playwright/cli playwright-cli -s=cps2390 run-code --filename verify-isolation.js
```

Checks cover all 497 question completions and available explanations, all 458 option explanations, migration back to source keys, filters, persistence, storage-denied operation, and answered layouts from 320 to 1440 pixels. Isolation checks use independent browser contexts. The local cross-course bridge requires the MATH3700 HTML at `tmp/math-index.html` (copy it from the sibling course checkout); public isolation checks do not need that fixture. See `docs/verification.json` and the additional course checks in `docs/` for verified results.

## License and attribution

Application code is provided under the [MIT License](LICENSE). Original course questions and answer keys retain their respective authors' rights; the code license does not relicense those materials. See [CONTENT_NOTICE.md](CONTENT_NOTICE.md).
