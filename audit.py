"""Find errors in sample (dummy) fiber segment data using Python and SQL."""
import sqlite3

ROWS = [  # segment_id, area, length_m, fiber_count
    ("S1", "North", 120, 24), ("S2", "North", -5, 48), ("S3", "South", 300, 50),
    ("S4", "South", 210, 144), ("S4", "South", 210, 144), ("S5", "East", None, 72),
]

CHECKS = {
    "Missing or invalid length": "SELECT segment_id FROM seg WHERE length_m IS NULL OR length_m <= 0",
    "Unknown fiber count": "SELECT segment_id FROM seg WHERE fiber_count NOT IN (24,48,72,96,144)",
    "Duplicate segment": "SELECT segment_id FROM seg GROUP BY segment_id HAVING COUNT(*) > 1",
}

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE seg (segment_id TEXT, area TEXT, length_m REAL, fiber_count INT)")
db.executemany("INSERT INTO seg VALUES (?,?,?,?)", ROWS)

for name, query in CHECKS.items():
    ids = [row[0] for row in db.execute(query)]
    print(f"{name}: {ids}")
