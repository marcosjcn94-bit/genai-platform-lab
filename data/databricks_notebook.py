# Databricks notebook source
# Import this notebook and data/jobs/aggregate_usage.py into the same repository.
# Synthetic fixture only. Check Free Edition, runtime, and quotas before running.
# COMMAND ----------
from pathlib import Path
import sys

root = Path.cwd()
# Set the root of the checkout in the Databricks workspace if needed.
sys.path.insert(0, str(root / "data" / "jobs"))
from aggregate_usage import aggregate_usage, read_export

# COMMAND ----------
# Use an authorized Unity Catalog volume in Free Edition.
# Upload data/fixtures/usage-v1.json to the path below.
dbutils.widgets.text("fixture_path", "/Volumes/workspace/default/lab/usage-v1.json")
dbutils.widgets.text("output_path", "/Volumes/workspace/default/lab/daily")
fixture_path = dbutils.widgets.get("fixture_path")
output_path = dbutils.widgets.get("output_path")
result = aggregate_usage(read_export(spark, fixture_path))
display(result.orderBy("day", "application", "model"))

# COMMAND ----------
rows = {(str(r.day), r.application): r.asDict() for r in result.collect()}
assert rows[("2026-01-01", "app-a")]["total_tokens"] == 30
assert str(rows[("2026-01-01", "app-a")]["spend"]) == "0.300000000000"
assert rows[("2026-01-01", "app-b")]["spend"] is None
assert rows[("2026-01-01", "app-b")]["errors"] == 1
result.write.mode("overwrite").parquet(output_path)
print("The local fixture comparison passed.")
