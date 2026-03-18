## GSoC 2026 – HumanAI Screening Task

This repository contains the implementation of the screening task for Google Summer of Code 2026 under the HumanAI organization.

The goal is to build a minimal FOA ingestion and tagging pipeline that:
- Extracts structured fields from FOA URLs
- Applies rule-based and semantic tagging
- Outputs data in JSON and CSV formats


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

## Output Schema

Each FOA is structured as:

- foa_id
- title
- agency
- open_date
- close_date
- eligibility
- description
- award_range
- source_url
- rule_tags
- semantic_tags


## Limitations

- Current extraction relies on heuristic-based parsing and may not generalize across all FOA formats
- Dynamic websites (JavaScript-heavy) are not supported
- Some fields (e.g., eligibility, award range) may be partially extracted depending on structure

Future improvements include:
- Domain-specific parsers for NIH and Grants.gov
- Support for dynamic rendering using Playwright


## Installation

```bash
pip install -r requirements.txt

## Usage

Run the pipeline using:

```bash
python main.py --url "<FOA_URL>" --out_dir ./out

