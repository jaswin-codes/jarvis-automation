import re

# ── Command map ───────────────────────────────────────────────────────────────
COMMAND_MAP = {
    "lock"                : "locking",
    "jarvis lock"         : "locking",
    "sleep"               : "sleeping",
    "jarvis sleep"        : "sleeping",
    "open amathuba"       : "opening_amathuba",
    "jarvis open amathuba": "opening_amathuba",
    "open browser"        : "open_browser",
    "jarvis open browser" : "open_browser",
    "open claude"         : "open_claude",
    "jarvis open claude"  : "open_claude",
    "open calendar"       : "open_calendar",
    "jarvis open calendar": "open_calendar",
    "volume up"           : "volume_up",
    "jarvis volume up"    : "volume_up",
    "volume down"         : "volume_down",
    "jarvis volume down"  : "volume_down",
    "screenshot"          : "screenshot",
    "jarvis screenshot"   : "screenshot",
    "shutdown"            : "shutdown",
    "jarvis shutdown"     : "shutdown",
    "silent mode"         : "silent_mode",
    "jarvis silent mode"  : "silent_mode",
    "vocal mode"          : "vocal_mode",
    "jarvis vocal mode"   : "vocal_mode",
    "stop"                : "disarmed",
    "jarvis stop"         : "disarmed",
    "deactivate"          : "disarmed",
}

# ─────────────────────────────────────────────────────────────────────────────
def match_command(text):
    """Match spoken text to a command key with fuzzy fallback."""
    text = text.lower().strip()
    print(f"  [heard: '{text}']")

    # Exact match
    if text in COMMAND_MAP:
        return COMMAND_MAP[text]

    # Partial match
    for key in COMMAND_MAP:
        if key in text:
            return COMMAND_MAP[key]

    # ── Fuzzy fallbacks for commonly misheard words ───────────────────────────
    fuzzy_map = {
        "amity"    : "opening_amathuba",
        "mathuba"  : "opening_amathuba",
        "muthuba"  : "opening_amathuba",
        "amathuba" : "opening_amathuba",
        "lock"     : "locking",
        "sleep"    : "sleeping",
        "browser"  : "open_browser",
        "claude"   : "open_claude",
        "clawed"   : "open_claude",
        "calendar" : "open_calendar",
        "volume"   : "volume_down" if re.search(r"\b(down|lower|decrease|reduce)\b", text) else "volume_up",
        "screenshot": "screenshot",
    }

    for fuzzy_key, action in fuzzy_map.items():
        if fuzzy_key in text:
            print(f"  [fuzzy match: '{fuzzy_key}' → '{action}']")
            return action

    return None
