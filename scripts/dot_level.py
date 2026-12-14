#!/usr/bin/env python3
"""dot_level — how much the dot-commands may do on this machine.

    full          everything (the default, the behaviour before this param)
    no_launch     no command opens a session window (.new, .proj !new, .sess !r ...)
    session_only  also no command that lists or reads OTHER sessions (.sess, .proj, .proc)

Friction, not a security boundary: a session that can be prompted can still be asked
to read another transcript or to start claude itself. What it removes is the one
command that does it - typed from the phone through Remote Control, or fired by a cron
job the model scheduled (a hook cannot tell those from a typed prompt). Design:
CLAUDETTE_DESIGN.md "Dot-commands: restricting launches and cross-session reads".

Each REGISTRY row declares its class in its flags (dot_registry.py):
    "reads":  "own" | "others"        (others = other sessions or projects)
    "launch": None | "bang" | "always" (opens a session: with a "!" word, or always)

Read only after a command matched, so an ordinary prompt never pays for prefs.
"""
import dot_common as dc

LEVELS = ("full", "no_launch", "session_only")
PARAM = "dot_level"


def level():
    """(level, bad) — bad is the stored value when it is not one of LEVELS.

    An unknown value (a typo such as "no-launch") is read as the STRICTEST level:
    someone who wrote anything at all meant to restrict, and a typo must not
    silently grant everything. The refusal names the bad value, so it is loud."""
    try:
        import prefs
        v = prefs.param(PARAM, "full")
    except Exception:
        return "full", None          # no prefs at all: nothing was ever restricted
    if v in LEVELS:
        return v, None
    return "session_only", v


def blocks_launch(lvl):
    return lvl != "full"


def blocks_others(lvl):
    return lvl == "session_only"


def _why(lvl, bad):
    if bad is not None:
        # The levels themselves are listed by _how(), on the next line.
        return "%s %r is not a level - read as session_only" % (PARAM, str(bad)[:12])
    return "%s is %s on this machine" % (PARAM, lvl)


def _how():
    return ("%s   change it with /claudette prefs (%s: %s)%s"
            % (dc.TIME, PARAM, " | ".join(LEVELS), dc.R))


def command_refusal(entry):
    """Lines refusing a whole command, or None when it may run.
    entry: a dot_registry.REGISTRY row."""
    lvl, bad = level()
    flags = entry[4]
    name = entry[0][0]
    blocked = ((blocks_others(lvl) and flags.get("reads") == "others")
               or (blocks_launch(lvl) and flags.get("launch") == "always"))
    if not blocked:
        return None
    return ["%s.%s%s %s— blocked here: %s%s" % (dc.ACT, name, dc.R, dc.RED,
                                               _why(lvl, bad), dc.R), _how()]


def launch_refusal(head):
    """Lines refusing a session launch, or None when launches are allowed.
    head: the caller's own head (".proj !new", ".sess !r")."""
    lvl, bad = level()
    if not blocks_launch(lvl):
        return None
    return ["%s %s— nothing launched: %s%s" % (head, dc.RED, _why(lvl, bad), dc.R),
            _how()]


def index_mark(entry):
    """The 3-character indent of a "." index line: a mark when this level restricts
    the command. In the indent, not after the help, because the index lines are
    already near the width (a suffix pushed four of them past it)."""
    lvl, _bad = level()
    flags = entry[4]
    if ((blocks_others(lvl) and flags.get("reads") == "others")
            or (blocks_launch(lvl) and flags.get("launch") == "always")):
        return " × "
    if blocks_launch(lvl) and flags.get("launch") == "bang":
        return " ×!"
    return "   "


def index_footer():
    """The line explaining the marks, or None when nothing is restricted."""
    lvl, bad = level()
    if lvl == "full":
        return None
    marks = "× blocked" + (", ×! its ! actions" if lvl == "no_launch" else "")
    return ("%s%s — %s · /claudette prefs%s" % (dc.TIME, marks, _why(lvl, bad), dc.R))
