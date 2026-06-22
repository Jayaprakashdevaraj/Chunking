import csv
from io import StringIO

def parse_csv(stream) -> list:
    s = stream.read().decode('utf-8') if hasattr(stream, 'read') else str(stream)
    reader = csv.reader(StringIO(s))
    rows = [", ".join(row) for row in reader]
    return rows
