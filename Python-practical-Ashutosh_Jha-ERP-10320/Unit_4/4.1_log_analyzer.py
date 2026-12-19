# Name: Ashutosh Jha
# Roll Number: ERP-10320
# Unit: 4
# Question: 4.1

from datetime import datetime
from collections import Counter
import re

sample_lines = [
    "2026-12-17 09:00:00 INFO Server started successfully",
    "2026-12-17 09:02:00 INFO User login successful",
    "2026-12-17 09:04:00 WARNING High memory usage detected",
    "2026-12-17 09:06:00 ERROR Database connection failed",
    "2026-12-17 09:08:00 INFO Database connection restored",
    "2026-12-17 09:10:00 INFO User logout successful",
    "2026-12-17 09:12:00 WARNING Disk space running low",
    "2026-12-17 09:14:00 INFO Backup process started",
    "2026-12-17 09:16:00 INFO Backup process completed",
    "2026-12-17 09:18:00 ERROR File not found",
    "2026-12-17 09:20:00 INFO Server health check passed",
    "2026-12-17 09:22:00 WARNING Slow response detected",
    "2026-12-17 09:24:00 INFO New user registered",
    "2026-12-17 09:26:00 INFO Email notification sent",
    "2026-12-17 09:28:00 ERROR Network timeout occurred",
    "2026-12-17 09:30:00 INFO Network connection restored",
    "2026-12-17 09:32:00 WARNING CPU usage elevated",
    "2026-12-17 09:34:00 INFO Scheduled task completed",
    "2026-12-17 09:36:00 INFO Server status normal",
    "2026-12-17 09:38:00 ERROR Authentication failed"
]

with open("server.log", "w", encoding="utf-8") as file:
    file.write("\n".join(sample_lines) + "\n")

with open("server.log", "r", encoding="utf-8") as file:
    content = file.read()

lines = content.splitlines()
words = re.findall(r"\b[A-Za-z]+\b", content.lower())
severity = {level: sum(level in line for line in lines)
            for level in ("INFO", "WARNING", "ERROR")}
top_words = Counter(words).most_common(5)

report = [
    "SERVER LOG ANALYSIS REPORT",
    "Generated: " + datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    f"Total lines: {len(lines)}",
    f"Total words: {len(words)}",
    f"Total characters: {len(content)}",
    "Severity counts:"
]
report += [f"{key}: {value}" for key, value in severity.items()]
report.append("Top 5 frequent words:")
report += [f"{word}: {count}" for word, count in top_words]

with open("report.txt", "w", encoding="utf-8") as file:
    file.write("\n".join(report))

with open("audit.txt", "a", encoding="utf-8") as file:
    file.write("Analysis executed at " + datetime.now().isoformat() + "\n")

print("\n".join(report))
print("\nCreated server.log, report.txt and audit.txt")
