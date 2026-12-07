"""Tests for reelmind_ocr. Run with: python3 test_ocr_filter.py"""
from reelmind_ocr import drop_watermarks, parse_tsv, similarity

HEADER = "level\tpage_num\tblock_num\tpar_num\tline_num\tword_num\tleft\ttop\twidth\theight\tconf\ttext"


def row(block, line, word, conf, text):
    return f"5\t1\t{block}\t1\t{line}\t{word}\t0\t0\t10\t10\t{conf}\t{text}"


def test_confidence_filter_and_grouping():
    tsv = "\n".join([
        HEADER,
        row(1, 1, 1, 91, "Drink"),
        row(1, 1, 2, 88, "water"),
        row(1, 1, 3, 30, "xqzv"),      # low confidence: must be dropped
        row(2, 1, 1, 95, "First"),
        row(2, 1, 2, 90, "step"),
    ])
    assert parse_tsv(tsv) == ["Drink water", "First step"]


def test_similarity_tolerates_ocr_noise():
    assert similarity("@someaccount", "@someaccounl") >= 0.65
    assert similarity("@someaccount", "completely different sentence here") < 0.65


def test_watermark_is_removed_unique_text_kept():
    watermark_variants = ["@someaccount", "@someaccounl", "@somaccount", "@someaccount"]
    frames = []
    for i in range(10):
        lines = [watermark_variants[i % 4]]
        if i == 2:
            lines.append("Step one: write it down")
        if i == 6:
            lines.append("Step two: review weekly")
        frames.append(lines)
    result = drop_watermarks(frames)
    assert "Step one: write it down" in result
    assert "Step two: review weekly" in result
    assert not any("account" in line.lower() or "accoun" in line.lower() for line in result)


def test_few_frames_keep_everything():
    frames = [["Only one frame text"], ["Another line"]]
    assert drop_watermarks(frames) == ["Only one frame text", "Another line"]


if __name__ == "__main__":
    test_confidence_filter_and_grouping()
    test_similarity_tolerates_ocr_noise()
    test_watermark_is_removed_unique_text_kept()
    test_few_frames_keep_everything()
    print("all tests passed")
