# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is an LLM evaluation project called "eval-books" for comparing responses from 3+ different LLM models and reasoning systems. The project evaluates model performance across various categories using structured experiments stored as YAML files.

## Development Setup

- **Python Version**: 3.13 (specified in `.python-version`)
- **Package Manager**: `uv` is available and should be used for dependency management
- **Project Configuration**: Uses `pyproject.toml` for project metadata and dependencies

## Commands

### Install dependencies
```bash
uv pip install -e .
```

### Run the main script
```bash
python main.py
```

## Project Structure

- `main.py`: Entry point for the application (currently contains basic hello world template)
- `data/`: Contains text files of various classic books for processing/evaluation
- `experiments/`: Contains individual experiment folders with YAML evaluation files
  - Each experiment folder contains an `evaluation.yaml` with:
    - Categories and their descriptions
    - Questions for each category with correct answers
    - Responses from each LLM system being evaluated
    - Evaluation metrics and scoring criteria
- `pyproject.toml`: Project configuration and dependencies

## Experiment YAML Structure

Each experiment YAML file contains:
- **experiment**: Metadata including:
  - `name`: Name of the experiment
  - `description`: Brief description of what's being evaluated
  - `file`: Path to the book file in data/ folder being used for context
  - `date`: Date of the experiment
- **categories**: Groups of questions by category name (no descriptions)
- **questions**: Specific questions with IDs and correct answers
- **systems**: List of LLM models being evaluated (GPT-4, Claude, Gemini, etc.)
- **responses**: Actual responses from each system for each question
- **evaluation_metrics**: Scoring criteria and additional metrics to track

## Available Books for Experiments

The `data/` folder contains the following texts that can be referenced in experiments:
- `darwin.txt`, `darwin2.txt` - Darwin's works
- `herodotus1.txt`, `herodotus2.txt` - Herodotus histories
- `iliad.txt` - Homer's Iliad
- `odyssey.txt` - Homer's Odyssey
- `lives.txt` - Plutarch's Lives