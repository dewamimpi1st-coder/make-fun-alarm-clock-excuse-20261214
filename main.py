"""Write the alarm clock's one-line excuse to the grader output folder."""

import os


OPENING = "You moved me from"
WAKE_TIMES = ["6:00", "6:30", "7:00"]
CLOSING = "before bed, so I assumed we were both just making suggestions."


def assemble_excuse():
    """Join the opening, each postponed wake time, and the closing line."""
    pieces = []
    pieces.append(OPENING)
    index = 0
    while index < len(WAKE_TIMES):
        if index == 0:
            pieces.append(WAKE_TIMES[index])
        else:
            pieces.append("to")
            pieces.append(WAKE_TIMES[index])
        index += 1
    pieces.append(CLOSING)
    line = ""
    for piece in pieces:
        if line == "":
            line = piece
        else:
            line = line + " " + piece
    return line


def resolve_output_directory():
    """Return the output folder the grader provides, with its usual default."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured is None:
        folder = "/output"
    elif configured == "":
        folder = "/output"
    else:
        folder = configured
    return folder


def prepare_destination(folder):
    """Create the output folder if needed and return the entry.txt path."""
    if os.path.isdir(folder):
        pass
    else:
        os.makedirs(folder, exist_ok=True)
    destination = os.path.join(folder, "entry.txt")
    return destination


def write_entry(destination, line):
    """Write the line plus one trailing newline, then make it readable."""
    chunks = []
    chunks.append(line)
    chunks.append("\n")
    handle = open(destination, "w", encoding="utf-8", newline="\n")
    try:
        for chunk in chunks:
            handle.write(chunk)
    finally:
        handle.close()
    os.chmod(destination, 0o644)
    return destination


def main():
    """Assemble the excuse and write it to the resolved destination."""
    folder = resolve_output_directory()
    destination = prepare_destination(folder)
    line = assemble_excuse()
    written = write_entry(destination, line)
    return written


if __name__ == "__main__":
    main()
