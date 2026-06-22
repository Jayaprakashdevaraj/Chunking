import sys
import os
import pytest

# Ensure backend directory is on sys.path so `app` package is importable during tests
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.parsers.text_parser import parse_text
from app.parsers.csv_parser import parse_csv
from app.chunking import chunk_texts
from app import auth


def test_parse_text_from_string():
    s = "Hello world"
    result = parse_text(s)
    assert isinstance(result, list)
    assert result[0] == "Hello world"


def test_parse_csv_simple():
    csv_data = b"a,b,c\n1,2,3"
    rows = parse_csv(type('S', (), {'read': lambda self: csv_data})())
    assert any('1' in r for r in rows)


def test_chunking():
    text = ["x" * 1200]
    chunks = chunk_texts(text, chunk_size=500)
    assert len(chunks) == 3


def test_token_create_and_decode():
    payload = {"sub": "tester@example.com"}
    token = auth.create_access_token(payload)
    decoded = auth.decode_token(token)
    assert decoded.get("sub") == payload["sub"]
