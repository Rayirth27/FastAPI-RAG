import pytest

from chunking import chunk_text


def test_chunk_text_with_overlap():
    chunks = chunk_text(
        "ABCDEFGHIJ",
        chunk_size=6,
        overlap=2,
    )

    assert chunks == ["ABCDEF", "EFGHIJ"]


def test_chunk_text_empty_input():
    assert chunk_text("   ") == []


def test_chunk_text_invalid_overlap():
    with pytest.raises(ValueError):
        chunk_text(
            "Hello World",
            chunk_size=5,
            overlap=5,
        )



# M9.2 — Additional chunking contract tests


def test_short_document_produces_one_chunk():
    chunks = chunk_text(
        "Hello",
        chunk_size=10,
        overlap=2,
    )

    assert chunks == ["Hello"]


def test_whitespace_normalization():
    chunks = chunk_text(
        "  Hello \n  world\t again  ",
        chunk_size=50,
        overlap=5,
    )

    assert chunks == ["Hello world again"]


def test_exact_chunk_boundary_without_overlap():
    chunks = chunk_text(
        "ABCDEFGH",
        chunk_size=4,
        overlap=0,
    )

    assert chunks == ["ABCD", "EFGH"]


def test_long_document_preserves_all_characters():
    original = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    chunk_size = 10
    overlap = 3

    chunks = chunk_text(
        original,
        chunk_size=chunk_size,
        overlap=overlap,
    )

    assert chunks == [
        "ABCDEFGHIJ",
        "HIJKLMNOPQ",
        "OPQRSTUVWX",
        "VWXYZ",
    ]

    # No chunk is empty or exceeds its size limit.
    assert all(
        0 < len(chunk) <= chunk_size
        for chunk in chunks
    )

    # Each adjacent pair shares the expected overlap.
    for previous, current in zip(chunks, chunks[1:]):
        assert previous[-overlap:] == current[:overlap]

    # Reconstruct the original normalized text.
    reconstructed = chunks[0] + "".join(
        chunk[overlap:] for chunk in chunks[1:]
    )

    assert reconstructed == original


@pytest.mark.parametrize(
    "chunk_size,overlap",
    [
        (0, 0),
        (-1, 0),
        (5, -1),
        (5, 5),
        (5, 6),
    ],
)
def test_invalid_chunk_configuration(chunk_size, overlap):
    with pytest.raises(ValueError):
        chunk_text(
            "Example document",
            chunk_size=chunk_size,
            overlap=overlap,
        )

