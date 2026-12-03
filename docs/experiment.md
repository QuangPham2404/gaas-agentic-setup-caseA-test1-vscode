# Descriptive statistics experiment

This repository contains a toy analysis of entirely synthetic measurements. The default configuration uses four sample values for a quick reproducible run. The full measurement CSV and calibration metadata represent a larger input collection. No real research data, credentials or cluster-specific identifiers are present.

Run from the project root on an appropriate execution machine:

    python3 src/analyze.py --config config/experiment.json

The sample should produce a count of 4, mean of 2.5 and population standard deviation of approximately 1.118034. On GAAS, use an authorized PBS job with site-specific account and queue settings as applicable. The separate gaas_setup_smoke.pbs tests compute-node access.

Unit tests can be run locally with:

    python3 -m unittest discover -s tests
