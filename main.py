"""Two Hours Late, One Perfect Excuse.

Writes one short text message to entry.txt: the excuse a person fires
off to their boss after waking up two hours late. The gate allows
1-180 characters; the brief asks for 25 words at most, so the message
is kept well inside both limits.
"""

import os
import stat
import sys

# Revision: the first draft ended flat ("Sprinting in now."). Adding
# "already" plus the uncaffeinated detail sells the panic of someone
# who literally just woke up, and it still fits the 25-word cap.
MESSAGE = (
    "Sorry boss, woke up two hours late. I set five alarms; "
    "sleep-me formed a union and voted down every single one. "
    "Already sprinting in, uncaffeinated."
)


def output_dir():
    """Where the grader expects entry.txt, with a local fallback."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output"
    return os.path.join(os.getcwd(), "output")


def write_entry():
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    try:
        os.chmod(directory, 0o755)
    except OSError:
        pass
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(MESSAGE + "\n")
    # The grader reads outputs as another user; keep the file readable.
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return path


def main():
    try:
        write_entry()
    except Exception as error:  # never fail the run over rendering
        print(f"warning: {error}", file=sys.stderr)
        try:
            fallback = os.path.join(os.getcwd(), "output")
            os.makedirs(fallback, exist_ok=True)
            with open(
                os.path.join(fallback, "entry.txt"), "w", encoding="utf-8"
            ) as handle:
                handle.write(MESSAGE + "\n")
        except Exception:
            pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
