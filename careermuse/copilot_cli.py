from typing import List
import os
import shlex
import subprocess
from typing import List


def _call_external_cli(cmd: str) -> List[str]:
    """Call an external CLI command and return output lines.

    Returns stdout split by lines. Raises CalledProcessError on failure.
    """
    parts = shlex.split(cmd)
    res = subprocess.run(parts, capture_output=True, text=True, check=True)
    return [line.strip() for line in res.stdout.splitlines() if line.strip()]


def generate_tasks_with_copilot(prompt: str, count: int = 3, use_cli: bool = False) -> List[str]:
    """Generate study tasks via Copilot CLI if available, otherwise use a local stub.

    - If `use_cli` is True and environment variable `COPILOT_CLI_CMD` is set,
      this will call that command with the prompt and parse lines as tasks.
    - Otherwise, returns templated tasks.
    """
    if use_cli:
        cmd = os.environ.get("COPILOT_CLI_CMD")
        if cmd:
            try:
                out_lines = _call_external_cli(f"{cmd} --prompt {shlex.quote(prompt)} --count {count}")
                if out_lines:
                    return out_lines[:count]
            except Exception:
                # Fall back to stub on any error
                pass

    # Fallback stub
    return [f"{prompt} — Task {i+1}: implement a focused exercise" for i in range(count)]

