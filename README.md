# HPC Data Structure Optimization

Compares linear search with dictionary lookup for scientific records with unique IDs. Uses Python 3 and standard libraries only.

## Run

```bash
python test_optimization.py
python performance_analysis.py
```

The benchmark uses the same 100 requests for both methods, five trials, and four dataset sizes. Results are saved to `results.csv`. Index construction time is measured separately. The memory columns distinguish shallow container size from peak additional allocation during index construction. Values and keys are shared with the original list, so these are not total process memory measurements. The dictionary is intended for unique IDs only.

The included results and logs are from a sample execution; rerun locally to reproduce and capture your own screenshots. Hardware and runtime affect measurements.
