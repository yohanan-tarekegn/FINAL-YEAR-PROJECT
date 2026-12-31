"""Reading uploaded CSV files for the schedule and the curriculum (FR-62 to FR-71).

A file is read as text only (never executed). It must be small, UTF-8, with the expected header. Every problem is reported with its
row number so the person can fix the file; one bad row means nothing is saved."""
import csv
import io

from rest_framework.exceptions import ValidationError

MAX_BYTES = 1_000_000
MAX_ROWS = 5000


def read_rows(upload, required, optional=()):
    """Returns [(row_number, {column: stripped text})]. Row 1 is the header, so data starts at row 2."""
    if upload is None:
        raise ValidationError({'detail': 'Choose a CSV file to upload.'})
    if upload.size > MAX_BYTES:
        raise ValidationError({'detail': 'The file is too large. The limit is 1 MB.'})
    try:
        text = upload.read().decode('utf-8-sig')
    except UnicodeDecodeError:
        raise ValidationError({'detail': 'The file must be a CSV saved as UTF-8 text.'})
    reader = csv.DictReader(io.StringIO(text))
    header = [h.strip().lower() for h in (reader.fieldnames or [])]
    missing = [c for c in required if c not in header]
    if missing:
        raise ValidationError({'detail': 'The header row is missing: ' + ', '.join(missing) + '.'})
    unknown = [h for h in header if h not in set(required) | set(optional)]
    if unknown:
        raise ValidationError({'detail': 'Unknown column(s): ' + ', '.join(unknown) + '.'})
    rows = []
    for number, raw in enumerate(reader, start=2):
        row = {(k or '').strip().lower(): (v or '').strip() for k, v in raw.items() if k is not None}
        if not any(row.values()):
            continue
        rows.append((number, row))
        if len(rows) > MAX_ROWS:
            raise ValidationError({'detail': f'The file has more than {MAX_ROWS} rows.'})
    if not rows:
        raise ValidationError({'detail': 'The file has no data rows.'})
    return rows


def find_cycle(edges):
    """`edges` maps a course code to the codes it requires. Returns one cycle as a list of codes (first == last), or None."""
    WHITE, GREY, BLACK = 0, 1, 2
    colour = {}
    stack = []

    def visit(node):
        colour[node] = GREY
        stack.append(node)
        for nxt in edges.get(node, ()):
            if colour.get(nxt, WHITE) == GREY:
                return stack[stack.index(nxt):] + [nxt]
            if colour.get(nxt, WHITE) == WHITE:
                found = visit(nxt)
                if found:
                    return found
        stack.pop()
        colour[node] = BLACK
        return None

    for start in list(edges):
        if colour.get(start, WHITE) == WHITE:
            found = visit(start)
            if found:
                return found
    return None
