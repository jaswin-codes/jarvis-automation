# Run: python test_commands.py  (no mic, camera or speakers needed)
from modules.commands import match_command

assert match_command("Volume Down") == "volume_down"
assert match_command("jarvis open calendar please") == "open_calendar"
assert match_command("open the clawed thing") == "open_claude"   # misheard "Claude"
assert match_command("turn down the volume") == "volume_down"
assert match_command("lower the volume") == "volume_down"
assert match_command("turn up the volume") == "volume_up"
assert match_command("what a nice day") is None

print("✅ test_commands passed")
