"""Write the alarm clock's one-line excuse to the grader output folder."""

import os


EXCUSE = (
    "You moved me from 6:00 to 6:30 to 7:00 before bed, "
    "so I assumed we were both just making suggestions."
)


def output_directory():
    """Return the output folder the grader provides, with its usual default."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return configured
    return "/output"


def write_excuse():
    """Write the single excuse line as a fresh, readable entry.txt file."""
    folder = output_directory()
    os.makedirs(folder, exist_ok=True)
    destination = os.path.join(folder, "entry.txt")
    with open(destination, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE)
        handle.write("\n")
    os.chmod(destination, 0o644)
    return destination


if __name__ == "__main__":
    write_excuse()
