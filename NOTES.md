# Notes

**What broke**
- `min_years` used the last number in the text, so "0-2 yrs" gave 2 and "1-3 years" gave 3. Those fresher-friendly posts failed `is_fresher` and vanished from the feed.
- `normalize_city` looked up aliases with the raw string, so "Bangalore" missed the lowercase key and stayed "Bangalore".
- `dedupe` compared company/title/city case-sensitively, so "Data Analyst" and "DATA ANALYST" in "Pune"/"pune" counted as two posts.

**What I changed** (only `jobfeed/feed.py`, tests untouched)
- `min_years` now takes the lowest number; `normalize_city` lowercases before the alias lookup; `dedupe` keys on case-folded, whitespace-collapsed values with the city normalized.

**Thrown away:** nothing. The URL was never part of the dedupe key, so tracking params needed no handling.
