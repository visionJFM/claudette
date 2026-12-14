# Changelog

Each published version of claudette, newest first. The numbers follow
[Semantic Versioning](https://semver.org):
- the first number changes when an update needs more than `/claudette update`, such as a
  reinstall or a feature removed;
- the second when a feature, a verb or a dot-command is added;
- the third for fixes and wording.

## [1.3.0] - 2026-12-14

- New `dot_level` setting (`/claudette prefs`), asked once at the next `/claudette update`: how
  much the dot-commands may do on this machine.
  - `full` (default) changes nothing.
  - `no_launch` refuses every command that opens a session window (`.new`, `.proj !new`,
    `.sess !r`).
  - `session_only` also refuses what lists other sessions and projects (`.sess`, `.proj`,
    `.proc`).
  These commands run the same way from the phone (Remote Control) or from a scheduled task the
  model created as from the keyboard. Refused commands stay in the `.` list, marked `×`. It
  makes these actions harder to trigger, but it is not a security boundary: a session can
  still be asked to do the same by other means.
- `.proj` and `.sess` keep their numbers after a search, so `.proj !new 44` still opens row 44
  of the full list shown just before. A number typed beside a scope or search words names the
  row that listing printed: `.proj :20 3` is row 3 of `.proj :20`. `.proj` hides temporary,
  deleted and pathless folders, and folders where every session was started by a program
  (tagged `app`); `.proj :hidden` lists them.
- `.proj !new <title>` names the new session with the text after the action.
- The push leak scan rule now pushes the commit it read, by its SHA, rather than the branch
  name, so a commit another session makes meanwhile waits for its own read.
- Turn style v4: `W` and `Go` numbers mean nothing outside the session or in a file, and each
  recommendation the user may take or leave separately gets its own `Go`.
- `.sess` no longer lists the short-lived session that updates the usage chart, and finds a
  session's folder even when its first prompt is very long.
- Auto-done no longer mistakes a scheduled task that was deleted or already ran for pending
  work, which kept it from running before an idle compaction.
- On Windows, the status line no longer flashes console windows, and one session runs only one
  status line refresh at a time.
- `/claudette sync` recognizes a development copy of claudette reliably on Windows.

## [1.2.6] - 2026-11-20

- `/claudette:done`, typed or run by the idle report, finds the temporary folders where other
  sessions left files: it now gets the session's id from Claude Code rather than from the
  model typing it, which could get it wrong and leave that check blind.

## [1.2.5] - 2026-11-18

- A pull that cannot authenticate quotes git's own error, in the report and in the update
  plan, instead of guessing an expired token.
- Run logs (`logs/config_runs/`) mask credentials: an `Authorization` or `extraHeader` value, a
  password in a URL, a `token=` value. Logs written by earlier versions are masked at the next
  update.
- The README shows how to read about a feature: type its number in `/claudette prefs` to see
  what it does, its benefit, its cost and the alternative, with a screenshot.

## [1.2.3] - 2026-11-18

- The update screen lets images through (PNG, JPEG, GIF whose first bytes match the
  extension), so a new screenshot no longer holds an install's update. Code that starts
  naming an image is held instead.

## [1.2.2] - 2026-11-18

- The README shows each feature under its own heading, with a screenshot.
- Skills you write are named with the owner prefix `my` until you set your own (it was the
  placeholder `username`).

## [1.2.1] - 2026-11-17

- The README shows a redrawn logo, at twice the size.

## [1.2.0] - 2026-11-17

- A reinstall replaces the files in place instead of moving the folder, so a program working
  in the folder (a session's hook, a terminal, an editor) no longer blocks it. What it
  replaces, the old history and edits included, goes to the backup folder, and its plan gives
  the exact undo command. A run stopped by a file held open completes when run again.
- The idle timer leaves the session's folder while it waits, so it no longer keeps a project
  folder from being renamed or deleted for up to an hour.

## [1.1.0] - 2026-11-17

- Updates of an install are screened before they land: nothing flagged, they land as before;
  a finding holds the update, unchanged on disk, until an agent has read the flagged changes,
  and asks you only when something is not clear. A development clone keeps its plain update.
- The install plan, the README and `SECURITY.md` say that a reinstall over an existing install
  runs the new scripts at once, through the status line and the hooks already loaded.

## [1.0.1] - 2026-11-17

- An install can no longer push: its clone's push address refuses every push, since an
  install only receives updates.
- The install instructions run the install script through `scripts/run.sh`, which finds
  Python whether it is called `python3` or `python`, and say that the install itself is the
  reversible trial.
- `SECURITY.md` lists the usage chart's move of its background session's transcript.

## [1.0.0] - 2026-11-17

First public release.
