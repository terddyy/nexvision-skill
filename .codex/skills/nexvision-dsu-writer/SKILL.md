---
name: nexvision-dsu-writer
description: Agentic NexVision Daily Standup Update (DSU) workspace manager. Use when the user wants to draft, polish, create, autosave, organize, or manage a DSU/daily update/standup update, including quick "I also did..." lists for today's completed work, using a DSU root folder with daily folders, profile memory, index memory, current-date formatting, previous DSU inference, blockers, and script-backed non-overwriting versioned saves.
---

# NexVision DSU Writer

Create, organize, and autosave NexVision Daily Standup Updates with minimal user effort. Treat the user-provided DSU root folder as the workspace database. Use `scripts/save_dsu.py` as the only supported path for DSU file/profile/index writes.

## Agentic Flow

1. Ask for the DSU root folder if it was not provided.
2. Inspect the root folder before asking follow-up questions:
   - Read `.nexvision-dsu-profile.json` if present.
   - Read `.nexvision-dsu-index.json` if present.
   - Scan recent DSU files in daily folders and older flat files.
   - Ignore empty files for inference, but mention them if they look recent.
3. Infer what is safe:
   - Sender name from profile, index, or consistent DSU history.
   - Format, tone, bullet length, project names, and recent work streams.
   - Candidate completed work from the latest DSU/index `What will be done today`.
   - Additional completed-work notes from the user's current message, especially phrases like `I also did this`, `did that`, `worked on X`, or semicolon/newline-separated work lists.
4. Ask only for missing daily facts:
   - Sender name, only if not inferred.
   - Last working day.
   - Confirmation or correction of inferred completed work, or completed work if no useful inference exists. If the user already gave quick completed-work notes, include them in the draft and ask only about unclear or missing items.
   - Today's planned work.
   - Blockers. Always ask; never assume none.
5. Draft the DSU in the required format.
6. Autosave the DSU with `scripts/save_dsu.py` once enough information exists.
7. Show the DSU text and saved path. Keep employee-facing output concise.

## Workspace Layout

Use this structure for new DSUs:

```text
[DSU root]/
  .nexvision-dsu-profile.json
  .nexvision-dsu-index.json
  YYYY-MM-DD/
    name.txt
```

Example:

```text
C:\Users\...\dsu\
  .nexvision-dsu-profile.json
  .nexvision-dsu-index.json
  2026-07-08\
    imogen.txt
```

Create the `YYYY-MM-DD` daily folder automatically if it does not exist.

## Profile And Index

Create or update `.nexvision-dsu-profile.json` automatically once the user's name is known:

```json
{
  "name": "Imogen",
  "preferred_format": "nexvision-dsu",
  "folder_structure": "daily",
  "file_pattern": "name.txt"
}
```

Create or update `.nexvision-dsu-index.json` after each saved DSU:

```json
{
  "entries": [
    {
      "date": "2026-07-08",
      "name": "Imogen",
      "path": "2026-07-08/imogen.txt",
      "last_working_day": "2026-07-07",
      "planned_today": [
        "Continue improving the campaign page functionality"
      ],
      "blockers": "None"
    }
  ]
}
```

Use JSON memory files as convenience only. Current user instructions override stored values.

## Save Rules

- Autosave by default after drafting a complete DSU by calling `scripts/save_dsu.py`.
- Pass the DSU root, name, date, display date, last working day, completed work, planned work, blockers, and full DSU text to the script.
- Pass each completed-work bullet as its own `--completed` argument when possible. If the user supplied a compact list, newline-separated list, or semicolon-separated list, split it into separate completed-work bullets before saving.
- Let the script create today's daily folder, write `name.txt`, create `name-v2.txt`/`name-v3.txt` when needed, and update profile/index JSON.
- Do not migrate old flat DSU files unless the user explicitly asks.
- Do not delete, rename, or rewrite older DSUs as part of normal DSU creation.

Example save command:

```powershell
python "<skill-folder>\scripts\save_dsu.py" `
  --root "C:\Users\Terddy.LAPTOP-CVSRCLGL\Desktop\nexvision-files\dsu" `
  --name "Terd" `
  --date "2026-07-08" `
  --display-date "July 8, 2026" `
  --last-working-day "2026-07-07" `
  --completed "Presented a CRM project" `
  --planned "Work on a logistics project" `
  --blockers "None" `
  --dsu-text "Terd
July 8, 2026

What was done yesterday
- Presented a CRM project

What will be done today
- Work on a logistics project

Any blockers?
- None"
```

The script prints JSON containing `saved_path`, `profile_path`, `index_path`, and `versioned`.
Parse the script JSON output and report the saved DSU path to the user. Mention profile/index paths only when they are relevant to setup, troubleshooting, or the user asks.

## Daily DSU Rules

- Use the current system date for today's DSU date.
- Format today's display date as `Month Day, Year`, for example `July 8, 2026`.
- Use today's folder date as `YYYY-MM-DD`.
- Ask for the last working day because it may not be the previous calendar day.
- Keep the heading `What was done yesterday` even when the last working day was not literally yesterday.
- If prior planned work is inferred as completed work, ask the user to confirm or correct it before using it.
- If the user calls the skill with a message like `I also did this, did that...`, treat those notes as completed work for today's DSU. Merge them with any confirmed inferred completed work, remove exact duplicates, polish the wording, and keep them under `What was done yesterday`.
- Write `- None` for blockers only when the user says there are no blockers.

## Quick Completed-Work Capture

Use this shortcut when the user's main input is a list of things already done:

```text
Use $nexvision-dsu-writer. I also did the login fix, reviewed the CRM campaign flow, and updated the dashboard copy.
```

Expected behavior:

- Read the DSU workspace as usual.
- Use the current date for the DSU.
- Convert the quick notes into concise completed-work bullets.
- Combine them with confirmed carryover work from the previous DSU when appropriate.
- Continue asking only for missing last working day, planned work, blockers, or unclear items.

## Sparse Or Messy History

- If the root folder is empty, create the workspace files and today's daily folder after collecting the DSU facts.
- If old files use names like `july-1-2026.txt`, read them for style/history only.
- If the latest file is empty, ignore it for inference and continue from the latest non-empty DSU/index entry.
- If multiple people appear in history and no profile exists, ask which name to use.

## Writing Rules

- Improve grammar, clarity, and professionalism.
- Use concise bullet points.
- Keep each bullet faithful to the user's notes.
- Do not invent work, blockers, tools, outcomes, or implementation details.
- Preserve project and product names as provided.
- Prefer the style found in the DSU workspace over generic wording.
- After saving, show the DSU and saved path.

## Output Format

```text
[Name]
[Month Day, Year]

What was done yesterday
- [Polished bullet]
- [Polished bullet]

What will be done today
- [Polished bullet]
- [Polished bullet]

Any blockers?
- [Blocker or None]
```

## Example Result

```text
Imogen
July 8, 2026

What was done yesterday
- Finished implementing missing functionality and features for selected pages
- Continued polishing the frontend design

What will be done today
- Continue improving the campaign page functionality
- Continue polishing the frontend design

Any blockers?
- None
```

Saved to:

```text
C:\Office\DSU\2026-07-08\imogen.txt
```
