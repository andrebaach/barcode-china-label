# Barcode China Label Tool

Adds "Made in China" text to Amazon FBA barcode PDF labels.

## Requirements

- Python 3.6+
- PyMuPDF

## Installation

```bash
pip install pymupdf
```

## Usage

1. Run the script:
   ```bash
   python add_china_label.py
   ```

2. Enter the path to your folder containing barcode PDFs when prompted

3. The script creates a new folder with `_CN Barcode` suffix containing the modified PDFs

## Example

```
$ python add_china_label.py

==================================================
  Barcode 'Made in China' Label Tool
==================================================

Enter folder path containing barcode PDFs: /path/to/barcodes

Found 29 PDF files
Output folder: /path/to/barcodes_CN Barcode

Processing: GLOCK-SPLDR-DF-CF-FBA.pdf... Done
Processing: FN509-SPLDR-DF-CF-FBA.pdf... Done
...

==================================================
Completed: 29 files processed
Output: /path/to/barcodes_CN Barcode
```
