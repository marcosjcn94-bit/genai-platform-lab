# Databricks Free Edition notebook

Run the same PySpark transformation in a second environment and compare the outputs. Use the Free Edition workspace and the embedded synthetic fixture.

1. Sign in to your Databricks Free Edition workspace.
2. Open **Workspace** and choose **Import** in the destination folder menu.
3. Select **File** and upload `data/databricks_demo.ipynb`.
4. Open the imported notebook and select **Serverless** compute.
5. Choose **Run all**. The notebook includes the fixture and transformation.
6. Check for `DATABRICKS_FIXTURE_OK` and `DATABRICKS_PARQUET_OK`. Share those messages or the cell error, leaving login information private.

For `app-a`, expect two requests, 30 tokens, and synthetic spend of 0.3. For `app-b`, expect one error and null spend. The last cell creates or reuses the `genai_platform_lab` volume in the current catalog and schema, and overwrites only its `fixture_daily` folder.

If volume creation is denied, choose a catalog and schema where you can create a volume and rerun the last cell. Record a blocker if there is no writable schema or the free compute quota is exhausted.

## Source and validation

Run `uv run python -m scripts.package_databricks` to regenerate the notebook from `data/jobs/aggregate_usage.py` and the versioned fixture. Make transformation changes in the canonical job.

The Python cells compiled locally and the transformation ran in local Spark. On October 2, 2026, the user reported the following remote outcomes:

```text
DATABRICKS_FIXTURE_OK: results match local PySpark
DATABRICKS_PARQUET_OK: idempotent rerun
```

The user reported these outcomes, and the remote workspace was outside the local validation. The result covers the embedded fixture and its Parquet output. AWS integration and remote processing of the full local export remain separate exercises.

[Import notebooks](https://docs.databricks.com/aws/en/notebooks/notebook-export-import) · [Free Edition limits](https://docs.databricks.com/aws/en/getting-started/free-edition-limitations)
