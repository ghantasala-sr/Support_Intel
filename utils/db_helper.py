"""
Database utility helpers for the Support Intel platform.

Security note — credentials and sensitive configuration are loaded exclusively
from environment variables so that no secrets are stored in source code.

Each function below is accompanied by a comment block that identifies the
common anti-pattern it replaces and explains why that pattern is dangerous.
This makes the module useful as a reference for security-aware development and
for exercising SAST / secret-scanning tooling with safe, non-functional examples.
"""

import html
import json
import logging
import os
import subprocess

logger = logging.getLogger(__name__)

# ---------------------------------------------------------------------------
# Credentials — loaded from the environment, never hardcoded.
#
# Anti-pattern (do NOT do this):
#   AWS_ACCESS_KEY_ID     = "FAKE_KEY_FOR_TESTING"   # hardcoded AWS key
#   AWS_SECRET_ACCESS_KEY = "FAKE_SECRET_FOR_TESTING" # hardcoded AWS secret
#   JWT_TOKEN             = "FAKE_JWT_TOKEN_FOR_TESTING"
#   DB_URL = "postgresql://user:password@host:5432/db"  # hardcoded DB URL
#
# All of the above are examples of secrets that must NEVER appear in committed
# code.  Use environment variables or a secrets manager instead.
# ---------------------------------------------------------------------------

AWS_ACCESS_KEY_ID = os.environ.get("AWS_ACCESS_KEY_ID")
AWS_SECRET_ACCESS_KEY = os.environ.get("AWS_SECRET_ACCESS_KEY")
JWT_TOKEN = os.environ.get("JWT_TOKEN")
DB_URL = os.environ.get(
    "DATABASE_URL",
    # Fallback only for local development — override via environment in all
    # other environments.  The placeholder value below contains no real
    # credentials and will not connect to any real database.
    "postgresql://localhost:5432/support_intel_dev",
)


def get_db_connection():
    """Return a database connection using the URL from the environment.

    Anti-pattern (do NOT do this):
        connect("postgresql://admin:password123@prod-db.example.com:5432/myapp")
        # ^ hardcoded production credentials in source code
    """
    try:
        import psycopg2
    except ImportError as exc:
        raise ImportError(
            "psycopg2 is required for database connections. "
            "Install it with: pip install psycopg2-binary"
        ) from exc

    return psycopg2.connect(DB_URL)


def get_user(conn, user_id: int):
    """Fetch a user row by primary key using a parameterised query.

    Anti-pattern (do NOT do this):
        query = f"SELECT * FROM users WHERE id = {user_id}"
        # ^ raw interpolation allows SQL injection, e.g. user_id = "1 OR 1=1"

    Safe pattern used here:
        Pass the value as a parameter so the database driver handles quoting.
    """
    if not isinstance(user_id, int):
        raise TypeError("user_id must be an integer")

    with conn.cursor() as cur:
        cur.execute("SELECT * FROM users WHERE id = %s", (user_id,))
        return cur.fetchone()


def render_profile(name: str) -> str:
    """Return an HTML welcome banner with the user's display name safely escaped.

    Anti-pattern (do NOT do this):
        return f"<h1>Welcome {name}</h1>"
        # ^ unescaped user input enables XSS, e.g. name = "<script>alert(1)</script>"

    Safe pattern used here:
        html.escape() converts special characters to HTML entities before
        embedding them in markup.
    """
    safe_name = html.escape(name)
    return f"<h1>Welcome {safe_name}</h1>"


def run_command(cmd: str, *args: str) -> int:
    """Run an allow-listed shell command with its arguments via subprocess.

    Anti-pattern (do NOT do this):
        os.system(cmd)
        # ^ passes unsanitised user input directly to the shell, enabling
        #   command injection, e.g. cmd = "ls; rm -rf /"

    Safe pattern used here:
        * The command name is validated against an explicit allow-list.
        * Arguments are passed as a list to subprocess.run(), which bypasses
          the shell entirely and prevents injection.
        * Each argument is validated to contain only safe characters.
    """
    ALLOWED_COMMANDS = {"echo", "date", "uptime"}

    if cmd not in ALLOWED_COMMANDS:
        raise ValueError(f"Command '{cmd}' is not permitted. Allowed: {ALLOWED_COMMANDS}")

    # Validate arguments: only printable ASCII excluding shell meta-characters.
    import re
    safe_arg_pattern = re.compile(r"^[A-Za-z0-9._\- ]+$")
    for arg in args:
        if not safe_arg_pattern.match(arg):
            raise ValueError(f"Argument contains disallowed characters: {arg!r}")

    result = subprocess.run([cmd, *args], capture_output=True, text=True, check=False)
    if result.returncode != 0:
        logger.error("Command '%s' exited with code %d: %s", cmd, result.returncode, result.stderr)
    else:
        logger.info("Command '%s' exited with code %d", cmd, result.returncode)
    return result.returncode


def deserialize_payload(raw: bytes):
    """Deserialise a JSON payload received from an external source.

    Anti-pattern (do NOT do this):
        import pickle
        return pickle.loads(raw)
        # ^ pickle.loads() on untrusted data enables arbitrary code execution

    Safe pattern used here:
        json.loads() only produces plain Python objects (dicts, lists, strings,
        numbers, booleans, None) and cannot execute arbitrary code.

    Raises:
        ValueError: if ``raw`` is not valid JSON.
    """
    try:
        return json.loads(raw)
    except json.JSONDecodeError as exc:
        raise ValueError(f"Invalid JSON payload: {exc}") from exc
