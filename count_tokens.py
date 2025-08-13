#!/usr/bin/env python3
"""Count tokens in text files using tiktoken."""

import argparse
import tiktoken
from pathlib import Path


def count_tokens(file_path: str, model: str = "gpt-4") -> int:
    """Count tokens in a text file for a specific model."""
    try:
        encoding = tiktoken.encoding_for_model(model)
    except KeyError:
        print(f"Warning: Model '{model}' not found. Using cl100k_base encoding.")
        encoding = tiktoken.get_encoding("cl100k_base")
    
    with open(file_path, 'r', encoding='utf-8') as f:
        text = f.read()
    
    tokens = encoding.encode(text)
    return len(tokens)


def main():
    parser = argparse.ArgumentParser(description="Count tokens in text files using tiktoken")
    parser.add_argument("file", help="Path to the text file")
    parser.add_argument(
        "-m", "--model",
        default="gpt-4",
        help="Model to use for tokenization (default: gpt-4)"
    )
    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Show additional information"
    )
    
    args = parser.parse_args()
    
    file_path = Path(args.file)
    if not file_path.exists():
        print(f"Error: File '{args.file}' not found")
        return 1
    
    if not file_path.is_file():
        print(f"Error: '{args.file}' is not a file")
        return 1
    
    token_count = count_tokens(args.file, args.model)
    
    if args.verbose:
        file_size = file_path.stat().st_size
        print(f"File: {args.file}")
        print(f"Model: {args.model}")
        print(f"File size: {file_size:,} bytes")
        print(f"Token count: {token_count:,}")
        print(f"Avg bytes/token: {file_size/token_count:.2f}")
    else:
        print(f"{token_count:,}")
    
    return 0


if __name__ == "__main__":
    exit(main())