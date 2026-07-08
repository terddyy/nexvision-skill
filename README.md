# NexVision DSU Writer

Official NexVision Codex skill for writing and saving Daily Standup Updates (DSUs).

The skill helps employees turn rough notes into the company DSU format, creates a dated DSU folder, saves the update, and remembers basic defaults for next time.

## What It Does

- Drafts a polished DSU from short notes.
- Uses today's system date automatically.
- Asks only for missing daily details.
- Creates a daily folder like `2026-07-08`.
- Saves the DSU as `name.txt`.
- Avoids overwriting existing DSUs by using `name-v2.txt`, `name-v3.txt`, and so on.
- Maintains profile and index files in the DSU root folder.

## Install

Copy this skill folder into your global Codex skills folder:

```text
C:\Users\<you>\.codex\skills\nexvision-dsu-writer
```

Expected global layout:

```text
.codex\skills\nexvision-dsu-writer\
  SKILL.md
  agents\openai.yaml
  scripts\save_dsu.py
```

## How To Use

Invoke the skill in Codex:

```text
Use $nexvision-dsu-writer to create and save my NexVision DSU.
```

If Codex asks for the DSU root folder, provide the folder where your DSUs should be stored:

```text
C:\Users\Terddy.LAPTOP-CVSRCLGL\Desktop\nexvision-files\dsu
```

Then provide the daily details:

```text
Name: Terd
Last working day: Saturday
What was done: Presented a CRM project
Today: Work on a logistics project
Blockers: None
```

## Output Format

The skill writes DSUs in this format:

```text
Terd
July 8, 2026

What was done yesterday
- Presented a CRM project

What will be done today
- Work on a logistics project

Any blockers?
- None
```

## Saved Files

New DSUs are saved under the DSU root folder:

```text
DSU_ROOT\
  .nexvision-dsu-profile.json
  .nexvision-dsu-index.json
  2026-07-08\
    terd.txt
```

If `terd.txt` already exists, the skill saves the next version:

```text
2026-07-08\
  terd.txt
  terd-v2.txt
  terd-v3.txt
```

## Memory Files

The skill creates these files in the DSU root folder:

- `.nexvision-dsu-profile.json`: stores the default name and folder preferences.
- `.nexvision-dsu-index.json`: stores saved DSU entries and recent work context.

These files help Codex ask fewer questions on later DSUs.

## Troubleshooting

- **The skill asks for my name again**: The profile file may not exist yet, or the DSU root folder changed.
- **The latest DSU is blank**: Blank files are ignored for inference.
- **A duplicate file was created**: This is expected. The skill never overwrites existing DSUs.
- **The script fails**: Confirm Python is available and the path to `scripts\save_dsu.py` exists.
- **The skill is not available in another project**: Install it under the global Codex skills folder, not only inside one project.

## Maintainer Checks

Validate the skill:

```powershell
python C:\Users\Terddy.LAPTOP-CVSRCLGL\.codex\skills\.system\skill-creator\scripts\quick_validate.py .codex\skills\nexvision-dsu-writer
```

Check the save script:

```powershell
python .codex\skills\nexvision-dsu-writer\scripts\save_dsu.py --help
```
