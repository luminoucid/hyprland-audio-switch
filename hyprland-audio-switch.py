#!/usr/bin/env python3
import subprocess
import re
from collections import deque

# --- CONFIGURATION ---

SKIP_SINK_NAMES = [
    "USB Audio S/PDIF Output",
    "",
]  # List of devices to skip, leave empty for no filtering
ENABLE_NOTIFICATIONS = True  # Set to False to disable notifications

# ---


def notify(message):
    """Send a notification if enabled."""
    if ENABLE_NOTIFICATIONS:
        subprocess.run(["dbus-launch", "notify-send", "Audio Switch", message])


def get_sinks():
    """Retrieve available audio sinks."""
    output = subprocess.check_output(["wpctl", "status"], encoding="utf-8")

    # Remove ASCII tree characters
    lines = (
        output.replace("├", "")
        .replace("─", "")
        .replace("│", "")
        .replace("└", "")
        .splitlines()
    )

    # Search for "Sinks:"
    sinks_index = next((i for i, line in enumerate(lines) if "Sinks:" in line), None)
    if sinks_index is None:
        return []

    # Extract sinks
    sinks = []
    for line in lines[sinks_index + 1 :]:
        if not line.strip():
            break
        sinks.append(line.strip())

    # Parse sinks
    parsed_sinks = []
    for sink in sinks:
        is_default = sink.startswith("*")  # Detect default sink
        sink = sink.lstrip("*").strip()

        sink_match = re.match(r"^(\d+)\.\s*([^\[]+)", sink)
        if sink_match:
            sink_id, sink_name = sink_match.groups()
            sink_name = sink_name.strip()
            if sink_name not in SKIP_SINK_NAMES:
                parsed_sinks.append(
                    {
                        "sink_id": int(sink_id),
                        "sink_name": sink_name,
                        "is_default": is_default,
                    }
                )

    return parsed_sinks


def set_and_confirm_sink(sink):
    # Set default device
    subprocess.run(["wpctl", "set-default", str(sink["sink_id"])])
    # Check that this sink is the new default
    sinks = get_sinks()
    new_default_index = current_default_index(sinks)
    print("testing new sink")
    print(f"Attempting to set to {sink['sink_id']}")
    print(f"Set to {sinks[new_default_index]['sink_id']}")
    if sink["sink_id"] == sinks[new_default_index]["sink_id"]:
        return True
    else:
        return False


def current_default_index(sinks) -> int:
    return next((i for i, sink in enumerate(sinks) if sink["is_default"]), -1)


def toggle_sink():
    """Switch to the next avaliable audio sink."""
    sinks = get_sinks()
    if not sinks:
        return

    # Find current default device
    current_index = current_default_index(sinks)
    if current_index == -1:
        return

    # Deque and rotate the list so the current sink is first
    sinks = deque(sinks)
    sinks.rotate(-current_index - 1)
    for sink in sinks:
        if set_and_confirm_sink(sink):
            notify(f"{sink['sink_name']}")
            break
    else:
        notify("Audio sink unchanged.")


# Execute script
toggle_sink()

