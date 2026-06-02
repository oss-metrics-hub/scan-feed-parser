"""scan-feed-parser: public grocery UPC flat-file tokenization package."""

from __future__ import annotations

TARGET_SINK = 'oss_scan_feed_parser_sink'


def run_scan_feed_parser(records: list[dict[str, object]]) -> dict[str, int]:
  """Normalizes public community webhook samples rows into local benchmark output streams."""
  accepted = sum(1 for row in records if row)
  return {"accepted": accepted, "skipped": len(records) - accepted}
