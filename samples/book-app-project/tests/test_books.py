import sys
import os
import re
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest
import books
from books import BookCollection


@pytest.fixture(autouse=True)
def use_temp_data_file(tmp_path, monkeypatch):
    """Use a temporary data file for each test."""
    temp_file = tmp_path / "data.json"
    temp_file.write_text("[]")
    monkeypatch.setattr(books, "DATA_FILE", str(temp_file))


def test_add_book():
    collection = BookCollection()
    initial_count = len(collection.books)
    collection.add_book("1984", "George Orwell", 1949)
    assert len(collection.books) == initial_count + 1
    book = collection.find_book_by_title("1984")
    assert book is not None
    assert book.author == "George Orwell"
    assert book.year == 1949
    assert book.read is False

def test_mark_book_as_read():
    collection = BookCollection()
    collection.add_book("Dune", "Frank Herbert", 1965)
    result = collection.mark_as_read("Dune")
    assert result is True
    book = collection.find_book_by_title("Dune")
    assert book.read is True

def test_mark_book_as_read_invalid():
    collection = BookCollection()
    result = collection.mark_as_read("Nonexistent Book")
    assert result is False

def test_remove_book():
    collection = BookCollection()
    collection.add_book("The Hobbit", "J.R.R. Tolkien", 1937)
    result = collection.remove_book("The Hobbit")
    assert result is True
    book = collection.find_book_by_title("The Hobbit")
    assert book is None

def test_remove_book_invalid():
    collection = BookCollection()
    result = collection.remove_book("Nonexistent Book")
    assert result is False

def test_add_book_empty_title_raises():
    collection = BookCollection()
    initial_count = len(collection.books)
    with pytest.raises(ValueError, match=re.escape("Title cannot be empty or whitespace-only.")):
        collection.add_book("", "George Orwell", 1949)
    assert len(collection.books) == initial_count

def test_add_book_whitespace_title_raises():
    collection = BookCollection()
    initial_count = len(collection.books)
    with pytest.raises(ValueError, match=re.escape("Title cannot be empty or whitespace-only.")):
        collection.add_book("   ", "George Orwell", 1949)
    assert len(collection.books) == initial_count

def test_add_book_non_string_title_raises():
    collection = BookCollection()
    initial_count = len(collection.books)
    with pytest.raises(ValueError, match=re.escape("Title must be a string.")):
        collection.add_book(None, "George Orwell", 1949)
    assert len(collection.books) == initial_count

def test_add_book_valid_title():
    collection = BookCollection()
    initial_count = len(collection.books)
    book = collection.add_book("Brave New World", "Aldous Huxley", 1932)
    assert len(collection.books) == initial_count + 1
    assert book.title == "Brave New World"
    found = collection.find_book_by_title("Brave New World")
    assert found is not None
    assert found.author == "Aldous Huxley"

def test_add_book_strips_padded_title():
    collection = BookCollection()
    book = collection.add_book("  Dune  ", "Frank Herbert", 1965)
    assert book.title == "Dune"
    found = collection.find_book_by_title("Dune")
    assert found is not None

def test_find_book_by_title_strips_lookup_argument():
    collection = BookCollection()
    collection.add_book("Dune", "Frank Herbert", 1965)
    found = collection.find_book_by_title("  Dune  ")
    assert found is not None
    assert found.title == "Dune"

def test_mark_as_read_with_padded_title():
    collection = BookCollection()
    collection.add_book("Dune", "Frank Herbert", 1965)
    result = collection.mark_as_read("  Dune  ")
    assert result is True
    book = collection.find_book_by_title("Dune")
    assert book.read is True
