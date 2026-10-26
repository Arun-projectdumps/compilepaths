"""Small helpers for writing roadmap data in scripts/shelves/*.py.

Items are defined by key, never by ID. scripts/generate-shelf-specs.py turns a key into a
permanent ID (block-<key>, concept-<key>, ...), so the same key means the same item in every
roadmap. Never change a key once published; change the label instead.
"""


def c(key, label, status="Required"):
    """A concept sub-block."""
    return ("concept", key, label, status)


def t(key, label, status="Required"):
    """A tool, language or framework sub-block."""
    return ("tool", key, label, status)


def L(block_key, label, status="Required"):
    """A sub-block that reuses the ID of a whole parent block taught in another branch."""
    return ("link", block_key, label, status)


def B(key, name, typ, desc, *subs):
    """A parent block. typ is Core, Choice or Optional."""
    return dict(key=key, name=name, type=typ, desc=desc, subs=list(subs))


def CP(key, name, desc):
    """A checkpoint (project) block."""
    return B(key, name, "Checkpoint", desc)
