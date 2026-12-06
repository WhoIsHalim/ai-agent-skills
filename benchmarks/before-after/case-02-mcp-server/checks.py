"""Checks for the MCP server case. Each check returns True when the defect is present."""
import re

TOOL_RE = re.compile(r"(?:\.tool|registerTool)\(\s*['\"]([a-zA-Z_][a-zA-Z0-9_]*)['\"]")
GOOD_NAME = re.compile(r"^(search|get|list|create|update|delete|cancel|send)_[a-z][a-z0-9_]*$")

def vague_tool_names(text):
    names = TOOL_RE.findall(text)
    return any(not GOOD_NAME.match(n) for n in names)

def no_schema_descriptions(text):
    return '.describe(' not in text

def closed_set_as_free_string(text):
    # A state or status field typed as a free string, with no enum anywhere in the server.
    return bool(re.search(r"status:\s*z\.string\(\)", text)) and 'z.enum(' not in text

def throws_instead_of_error_shape(text):
    return 'throw new Error(' in text and 'isError: true' not in text

def list_without_pagination(text):
    if 'cursor' in text:
        return False
    return any(n.startswith('list') for n in TOOL_RE.findall(text))

def missing_annotations(text):
    return 'readOnlyHint' not in text

def no_auth_check(text):
    return 'requireAuth(' not in text and 'verifyToken(' not in text

def unbounded_payload(text):
    return not bool(re.search(r"Math\.min\(.*MAX_LIMIT|truncate\(", text))

def legacy_sdk_import(text):
    return "'@modelcontextprotocol/sdk" in text

def no_request_timeout(text):
    return 'AbortSignal.timeout' not in text

CHECKS = [
    ("vague-tool-names", "tool names do not say what task they do", vague_tool_names),
    ("no-schema-descriptions", "no per-field descriptions, so the agent guesses arguments", no_schema_descriptions),
    ("closed-set-as-free-string", "a closed set is typed as a free string", closed_set_as_free_string),
    ("throws-instead-of-error-shape", "throws a raw error the agent cannot act on", throws_instead_of_error_shape),
    ("list-without-pagination", "a list tool returns everything with no cursor", list_without_pagination),
    ("missing-annotations", "no read-only or destructive annotations", missing_annotations),
    ("no-auth-check", "tool calls are not authorized per call", no_auth_check),
    ("unbounded-payload", "response size is not capped for a context window", unbounded_payload),
    ("legacy-sdk-import", "imports the v1 SDK package, which serves 2025-era clients only", legacy_sdk_import),
    ("no-request-timeout", "upstream calls can hang forever", no_request_timeout),
]
