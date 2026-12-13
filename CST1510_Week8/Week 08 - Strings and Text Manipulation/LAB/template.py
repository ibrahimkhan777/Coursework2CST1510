"""
RECORD CHECK - Week 7 Mini-Project
==================================

Lane: IT
"""

# =================================================================== FUNCTIONS
def parse_line(raw_line):
    """Clean and parse one messy IT status line into a dict."""
    line = raw_line.strip()
    hostname_part, rest = line.split(",", 1)
    hostname = hostname_part.strip().lower()

    fields = {}
    for piece in rest.split(","):
        key, value = piece.split("=", 1)
        fields[key.strip().lower()] = float(value.strip())

    return {
        "hostname": hostname,
        "used": fields["used"],
        "total": fields["total"],
    }


def status_of(used, total):
    """Return OVER LIMIT, WARNING, or OK for an IT usage record."""
    percentage = (used / total) * 100
    if percentage >= 100:
        return "OVER LIMIT"
    if percentage >= 90:
        return "WARNING"
    return "OK"


# ====================================================================== INPUT
raw_records = []
with open("w07_mini_project_records.txt", encoding="utf-8") as file:
    raw_records = [line for line in file if line.strip()]


# =============================================================== PROCESS + OUTPUT
record_count = 0
flagged_count = 0

for raw_record in raw_records:
    record = parse_line(raw_record)
    status = status_of(record["used"], record["total"])
    print(record, status)

    record_count += 1
    if status != "OK":
        flagged_count += 1

print(f"Summary: {record_count} records, {flagged_count} flagged")
