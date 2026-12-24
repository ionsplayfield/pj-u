# P.J. U

Pajama University. You choose what to learn and how much time you have. An AI plans the course, books your classes, keeps a register and grades your work.

It runs in Claude, ChatGPT, Gemini, or with no AI at all. One web page shows your timetable, attendance, grades and transcript.

![The P.J. U page for Sam, a made-up learner: this week's classes, grades and what's up next](docs/screenshot.png)

Draft 0.4.

## What you get

P.J. U copies six things from a real university:

- A thesis: one thing you will make or do by a set date.
- A program: a main subject with courses in order, plus smaller side subjects if you want them.
- Terms and a timetable: about a month per term, with classes at times you pick.
- An attendance register: each class is marked in, watch-only or missed. Watch-only is for tired days, and it still counts.
- Grades from work only: problem sets, tests and short checks after class. Missing a class never lowers a grade.
- A transcript: what you passed, and when.

## What's in the repo

- `PROMPT.md` is the main file. It tells the AI how to act as your dean: the rules, the setup questions, and how to keep things running.
- `university.html` is the page. It is one file, works offline and on a phone, and can make a calendar file. In Claude it updates live.
- `catalog.md` is a starter list of courses by subject, checked by hand, with the cost marked.
- `schema.md` describes `university.json`, the one file that holds your university.
- `sync-task.md` is a daily check-in for AIs that can run on a schedule.
- `SKILL.md` lets the whole folder work as a Claude skill.
- `index.html` is a short start page for people who have never used GitHub.
- `docs/` holds the pictures and the Zilla Slab font for the start page (SIL Open Font License).
- `examples/` has Sam, a made-up learner halfway through a data analyst program. Open `examples/sam.html` to see it.
- `tools/build.py` puts a `university.json` into the page.
- `CONTRIBUTING.md` and `.github/` cover reviews, resource reports and a weekly dead-link check.

## Quick start

You don't need to download anything or know any code. Open a new chat in Claude, ChatGPT or Gemini and paste this:

```
Read https://raw.githubusercontent.com/ionsplayfield/pj-u/main/PROMPT.md and follow it. Set up my university.
```

It starts with five short questions. The AI needs web access for this. If it can't open the link, use one of the setups below.

## Install

There is nothing to build. P.J. U is text files and one web page.

1. Get the files. Press Code, then Download ZIP, and unzip it. Or run `git clone https://github.com/ionsplayfield/pj-u.git`.
2. Open `examples/sam.html` in a browser to see a working example.
3. Pick a setup below. If you use Claude, start there: it is the only setup where the page updates itself and your calendar stays in step. Elsewhere you copy and paste once a week.

### Claude, as a Project

1. In Claude, make a new Project.
2. Paste all of `PROMPT.md` into the Project instructions.
3. Add `university.html`, `schema.md`, `catalog.md`, `sync-task.md` and `SKILL.md` as Project files.
4. Start a chat and say "Set up my university."

Claude asks the setup questions one at a time (five for the quick setup, fourteen for the full one) and suggests a program. Once you agree, it makes your page with its own private database. After that, its updates show on the page by themselves, and the marks you tap reach Claude. If your calendar is connected, it books your classes and keeps them in step when you move one. If it can run scheduled tasks, it checks in each day.

### Claude, as a skill

The repo folder is already a skill.

1. In the Claude apps, upload the ZIP from step 1 as a skill in settings. In Claude Code, clone the repo into `~/.claude/skills/pj-u`.
2. In any chat, say "Set up my university."

### ChatGPT or Gemini

1. Make a custom GPT in ChatGPT, or a Gem in Gemini.
2. For its instructions, write: "You are the dean of a personal university. Follow PROMPT.md exactly. Use schema.md for the data and catalog.md for resources."
3. Upload `PROMPT.md`, `schema.md`, `catalog.md` and `sync-task.md` as its knowledge files.
4. Say "Set up my university." When it gives you the JSON, open `university.html`, go to Data, paste it in and press Load what is in the box.

No custom GPT or Gem? Paste `PROMPT.md` as the first message of a normal chat.

### With no AI

1. Open `university.html` and go to Data.
2. Press Open a file and pick `examples/sam.json`, or a copy you have edited to fit you.

### Day to day

- After each class, tap In, Watch-only or Missed next to it. Marks are saved in that browser.
- Add classes to my calendar gives a file for Google, Apple or Outlook. Importing a newer file updates your classes, so you don't get doubles.
- Outside Claude, do the weekly close like this: press Export on the Data tab, paste it into your AI, then load what it gives back.

## Privacy

Your data stays in the file and in your browser. On a live Claude page it is kept in that page's database, and only you can read it. The page loads no outside fonts or scripts. Course links open only when you tap them.

## Putting your data into the page

```
python3 tools/build.py my-university.json my-university.html
```

## How it gets better

When a course ends, the AI asks three short questions and uses the answers for its next picks. You can share those answers with nothing personal in them, and they feed into the catalog. A weekly check flags dead links. See `CONTRIBUTING.md`.

## Built on

The catalog links to the [OSSU](https://github.com/ossu) course paths (MIT license) and the [Free Programming Books](https://github.com/EbookFoundation/free-programming-books) list (CC BY 4.0). It copies nothing from them.

## License

The code (`university.html`, `tools/`, `.github/`) is MIT, see `LICENSE`. Everything else, including `PROMPT.md`, the docs and `catalog.md`, is CC BY 4.0, see `LICENSE-docs`.
