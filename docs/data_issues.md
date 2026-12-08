# Data issues found during profiling

| # | Table | Column | Issue | Found by | Rows affected | Plan (stage 2) |
|---|-------|--------|-------|----------|---------------|----------------|
| 1 | transaction_items | all columns | Exact duplicate rows (same transaction_id + line_no + every other column). line_no must be unique within a receipt, so these are system re-sends, not real purchases | 01_primary_keys.sql | 2,185 rows (2169 receipts) | Remove with SELECT DISTINCT * in sabai_clean view |