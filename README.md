# P.J. U

**Pajama University.** Your own university, run by an AI dean, from wherever you're comfortable.

Turn any AI into the dean of your own private university. You tell it what you want to learn and how much time you have. It designs a program with a thesis, terms and courses, books your classes, keeps an attendance register, grades your work and runs a short weekly close. A single web page shows it all.

Draft 0.3.

## Why a university

Self-study tends to fail for two reasons: there is no shape, and nobody is counting. A university gives you both. This kit borrows the parts that work:

- **A thesis.** One concrete thing you will make or do by a date.
- **A program.** A major with a core path in order, plus optional minors, electives, breadth and studio courses.
- **Terms and a timetable.** A month at a time, with classes booked at times you chose.
- **An attendance register.** In, watch-only (for low-energy days, still counts) or missed. A kept week is a week you hit your target.
- **Grades from work only.** Problem sets, tests and short checks after a class. Attendance never touches your grade.
- **A transcript.** What you passed, with the date.

## What is in the kit

| File | What it does |
|---|---|
| `PROMPT.md` | The instructions for the AI: role, house rules, intake questions, how to keep it running. The heart of the kit. |
| `schema.md` | The format of `university.json`, the one file that holds your university. |
| `university.html` | The page. Today, Register, Grades, Program, Transcript and Data tabs. One file, no internet needed, works on a phone. In Claude it can run live: the AI updates it directly. It also gives a calendar file for any calendar app. |
| `catalog.md` | A checked starter list of courses by subject, from programming and AI to design, game development, languages and physical skills, with free or paid marked. The dean starts here. |
| `CONTRIBUTING.md`, `.github/` | How the catalog keeps improving: anonymous course reviews, resource reports, and a weekly check for dead links. |
| `sync-task.md` | A ready-made scheduled check-in: syncs the calendar, picks up marks, asks about unmarked classes, writes updates back. |
| `claude/SKILL.md` | The same instructions packaged as a Claude skill. |
| `examples/sam.json`, `examples/sam.html` | A made-up learner, Sam, partway through a data analyst program. Open `sam.html` to see a running university. |
| `tools/build.py` | Puts a `university.json` into the page. Python standard library only. |

## Install

There is nothing to build or install. P.J. U is a set of text files and one web page.

1. Get the files: press **Code → Download ZIP** on this page and unzip it, or run `git clone https://github.com/ionsplayfield/pj-u.git`.
2. Open `examples/sam.html` in any browser to see a running university for a made-up learner.
3. Pick one of the setups below.

### Claude: as a Project (easiest)

1. In Claude, create a new Project.
2. Paste the whole of `PROMPT.md` into the Project instructions.
3. Add these as Project files: `university.html`, `schema.md`, `catalog.md`, `sync-task.md`, `claude/SKILL.md`.
4. Start a chat in the Project and say **"Set up my university."**

Claude asks the setup questions one at a time, proposes a program, and once you agree, makes your page as a live artifact with its own private database. From then on its updates show up on the page by themselves, and marks you tap reach Claude. With a calendar connected, it books your classes and keeps them matched when you move them. With scheduled tasks available, it checks in on its own.

### Claude: as a skill

1. Make a folder called `pj-u`.
2. Put `claude/SKILL.md` in it, plus `PROMPT.md`, `schema.md`, `catalog.md`, `sync-task.md` and `university.html`.
3. Claude apps: zip the folder and upload it as a skill in Claude's settings. Claude Code: copy the folder to `~/.claude/skills/pj-u/`.
4. In any chat, say **"Set up my university."**

### ChatGPT or Gemini

1. Create a custom GPT (ChatGPT) or a Gem (Gemini).
2. In its instructions write: **"You are the dean of a personal university. Follow PROMPT.md exactly. Use schema.md for the data and catalog.md for resources."**
3. Upload `PROMPT.md`, `schema.md`, `catalog.md` and `sync-task.md` as its knowledge files.
4. Say **"Set up my university."** When it gives you the JSON, open `university.html`, go to **Data**, paste it and press **Load**.

No custom GPT or Gem? Paste `PROMPT.md` as the first message of a normal chat.

### On its own, no AI

1. Open `university.html` and go to **Data**.
2. Load `examples/sam.json`, or a copy you changed to fit you.

### Every day, whichever setup

- Tap **In**, **Watch-only** or **Missed** on each class card. Your marks stay in that browser.
- **Add classes to my calendar** gives a calendar file for Google, Apple or Outlook. Importing a newer one updates your classes instead of doubling them.
- For the weekly close outside Claude, press **Export** on the Data tab, paste it into your AI, and load what it gives back.

## Privacy

Everything stays in the file and in your browser, or, on a live Claude page, in that page's own database, which only you can read. The page loads no fonts or scripts from anywhere. Links in your courses open only when you tap them.

## Making a page with your data built in

```
python3 tools/build.py my-university.json my-university.html
```

## How it keeps getting better

Your AI asks three quick questions when a course ends and uses the answers to pick better next time. You can share those reviews, with nothing personal in them, so the catalog improves for everyone. A weekly check flags dead links. See `CONTRIBUTING.md`.

## Built on

- The starter catalog points to [OSSU](https://github.com/ossu) curricula (MIT license) and the [Free Programming Books](https://github.com/EbookFoundation/free-programming-books) list (CC BY 4.0). It links to them and copies nothing.

## License

Code (`university.html`, `tools/`, `.github/`) is under the MIT License, in `LICENSE`. Everything else, including `PROMPT.md`, the docs and `catalog.md`, is under Creative Commons Attribution 4.0 (CC BY 4.0), in `LICENSE-docs`.
