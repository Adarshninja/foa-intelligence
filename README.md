# FOA Intelligence Pipeline

## Overview
This project implements a pipeline to ingest, extract, and semantically tag Funding Opportunity Announcements (FOAs).

## Features
- FOA ingestion from URL
- Structured extraction (JSON + CSV)
- Rule-based tagging
- Semantic tagging using embeddings

## Sample Output

A sample run has been included in the `/out` directory:

- foa.json: Structured FOA data
- foa.csv: Tabular representation

This demonstrates the expected output format of the pipeline.

## Limitations

- Current extraction uses heuristic-based parsing
- Some FOA fields may not be fully structured due to varying formats
- Future work includes domain-specific parsers for Grants.gov and NSF

## Installation

```bash
pip install -r requirements.txt