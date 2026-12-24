# The university file (`university.json`)

One JSON file holds the whole university. The page reads it, and the AI writes it. Dates are `YYYY-MM-DD`, times are `HH:MM` (24-hour), months are `YYYY-MM`.

```json
{
  "kit": "personal-university",
  "version": 1,
  "university": { "name": "", "motto": "", "color": "#6b1d2f" },
  "learner":    { "name": "", "goal": "", "thesis": "", "start": "", "end": "",
                  "hoursPerWeek": 3, "when": "" },
  "rules":      { "weekTarget": 3 },
  "groups":     [ { "id": "core", "title": "Core path", "about": "" } ],
  "terms":      [ { "id": "2027-01", "name": "January", "about": "" } ],
  "courses":    [ ],
  "modules":    [ ],
  "classes":    [ ],
  "marks":      { },
  "checks":     [ ],
  "reviews":    [ ]
}
```

## `university`

| Field | What it is |
|---|---|
| `name` | Shown in the header, e.g. "Sam's university". |
| `motto` | One line under the name. Optional. |
| `color` | The header color, as a hex code. Pick a dark one: the header text is white. |

## `learner`

| Field | What it is |
|---|---|
| `name` | What to call them. A first name or nickname is enough. |
| `goal` | Why they are studying, in one line. |
| `thesis` | The one thing they will make or do by `end`. |
| `start`, `end` | First day and graduation day. |
| `hoursPerWeek` | Honest weekly hours. |
| `when` | When classes happen, in words, e.g. "Mon, Wed, Fri evenings". |

## `rules`

| Field | What it is |
|---|---|
| `weekTarget` | Attended classes that make a kept week. |

## `groups`

The sections of the program, in the order they show. The usual ids are `core`, `elective`, `minor`, `breadth`, `studio` and `parked`, but any id works. Each course points to one group. A minor is a group with an `area` name on its courses, so several minors can share the `minor` group.

## `terms`

In order. `id` is the month the term starts. The term that holds today is marked "Current term". The last term is marked "Thesis term".

## `courses`

| Field | What it is |
|---|---|
| `id` | Short, unique, lowercase, e.g. `stats1`. |
| `code` | Optional short code shown with the course. |
| `title` | Course name. |
| `group` | A group id. |
| `area` | Sub-heading inside the group, e.g. the minor's name. Optional. |
| `status` | `passed`, `live` (studying now), `term` (booked for a term), `later` or `parked`. |
| `term` | Term id, when `status` is `term`. |
| `order` | Position on the path. |
| `hours` | Rough total hours. Used to weight the GPA. |
| `url` | Link to the material. Must start with `https://`. |
| `source` | What it is and who made it. |
| `goal` | "You're done when…" |
| `next` | The one thing to do next. Shown on the Today page for live courses. |
| `progress` | 0 to 1. |
| `doneOn` | Date passed. |
| `notes` | List of short notes. |

## `modules`

The pieces of each term. `{ "id", "term", "order", "title", "done": false, "doneOn": "" }`. Done modules go on the transcript.

## `classes`

Booked study time. `{ "id", "date", "start", "end", "title", "short", "kind", "course", "url", "todo" }`. `short` is the label in the register. `kind` is `lecture`, `practice`, `problem-set`, `studio` or `review`. `todo` is one line on what to do in the class. A class with `"cancelled": true` is hidden.

A class keeps its `id` for life, even when it moves to another day. Marks and calendar events find it by that id.

## `marks`

Keyed by class id: `{ "<classId>": { "mark": "in" | "watch" | "missed", "at": "<ISO time>" } }`.

## `checks`

Graded work: `{ "id", "course", "title", "result": "pass" | "half" | "fail", "date", "note" }`. For each course, the latest check of each title counts.

## `reviews`

How a resource actually went, asked when a course ends or is dropped: `{ "course", "url", "subject", "useful": 1-5, "finished": true|false, "hours": 0, "level": "too easy" | "right" | "too hard", "note", "date" }`. The AI uses these to pick better next time. The page can share them without any personal data (see `CONTRIBUTING.md`).

## On a live page

When the page has its own database (for example a Claude artifact), the same data lives in two places:

| Where | What |
|---|---|
| `uni/main` | The whole object above, without `marks`. The AI writes it. |
| `marks/<classId>` | One document per mark: `{ "mark", "at", "by" }`. `by` is `"page"` when the learner tapped it, or the AI's name. |

The page listens to both and redraws when either changes. The JSON inside the page is only used until the database answers, or when there is no database.
