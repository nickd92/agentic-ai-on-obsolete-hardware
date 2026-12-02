#!/usr/bin/env python3

"""Extract numerical inference measurements from llama-server logs.

Prompt contents and generated text are not exported.
"""

import argparse
import csv
import re
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("logfile", type=Path)
parser.add_argument("output", type=Path)
args = parser.parse_args()

records = {}

for line in args.logfile.read_text(errors="replace").splitlines():
    task = re.search(r"\btask\s+(\d+)\s*\|", line)

    if not task:
        continue

    task_id = int(task.group(1))
    row = records.setdefault(task_id, {"task_id": task_id})

    prompt = re.search(r"new prompt,.*?task\.n_tokens\s*=\s*(\d+)", line)

    if prompt:
        row["total_prompt_tokens"] = int(prompt.group(1))

    timing = re.search(
        r"(prompt eval time|eval time)\s*=\s*"
        r"([\d.]+)\s*ms\s*/\s*(\d+)\s*tokens"
        r".*?([\d.]+)\s*tokens per second",
        line,
    )

    if timing:
        phase = "prompt" if timing.group(1).startswith("prompt") else "generation"

        row[f"{phase}_ms"] = float(timing.group(2))
        row[f"{phase}_tokens"] = int(timing.group(3))
        row[f"{phase}_tps"] = float(timing.group(4))

fields = [
    "task_id",
    "total_prompt_tokens",
    "prompt_tokens",
    "prompt_ms",
    "prompt_tps",
    "generation_tokens",
    "generation_ms",
    "generation_tps",
    "apparent_reuse_pct",
]

count = 0

with args.output.open("w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()

    for row in records.values():
        if not all(k in row for k in fields[:-1]):
            continue

        total = row["total_prompt_tokens"]
        processed = row["prompt_tokens"]

        row["apparent_reuse_pct"] = round(
            100 * (1 - processed / total), 3
        ) if total else ""

        writer.writerow(row)
        count += 1

print(f"Exported {count} complete timing records.")
print(f"Output: {args.output}")
