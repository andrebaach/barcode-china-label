#!/usr/bin/env python3
"""
Add "Made in China" label to Amazon FBA barcode PDFs.

This script processes barcode PDF files and adds "Made in China" text
centered below the product description on each label.
"""

import sys
from pathlib import Path

try:
    import fitz  # PyMuPDF
except ImportError:
    print("Error: PyMuPDF is not installed.")
    print("Please install it with: pip install pymupdf")
    sys.exit(1)


def add_china_label_to_pdf(input_path: Path, output_path: Path) -> bool:
    """
    Add "Made in China" text to a barcode PDF.

    Args:
        input_path: Path to the source PDF
        output_path: Path to save the modified PDF

    Returns:
        True if successful, False otherwise
    """
    try:
        doc = fitz.open(input_path)

        for page in doc:
            # Find the lowest text position on the page
            blocks = page.get_text("dict")["blocks"]
            max_y = 0
            for block in blocks:
                if "lines" in block:
                    for line in block["lines"]:
                        for span in line["spans"]:
                            if span['bbox'][3] > max_y:
                                max_y = span['bbox'][3]

            # Add "Made in China" text below the last line
            text = "Made in China"
            fontsize = 7

            # Calculate centered position
            text_width = fitz.get_text_length(text, fontname="helv", fontsize=fontsize)
            x_pos = (page.rect.width - text_width) / 2
            y_pos = max_y + 12  # 12 points below the last text

            # Insert the text
            page.insert_text(
                (x_pos, y_pos),
                text,
                fontname="helv",
                fontsize=fontsize,
                color=(0, 0, 0)
            )

        doc.save(output_path)
        doc.close()
        return True

    except Exception as e:
        print(f"  Error: {e}")
        return False


def process_folder(input_folder: Path) -> None:
    """
    Process all PDF files in a folder.

    Args:
        input_folder: Path to folder containing barcode PDFs
    """
    # Create output folder with "_CN Barcode" suffix
    output_folder = input_folder.parent / f"{input_folder.name}_CN Barcode"
    output_folder.mkdir(exist_ok=True)

    # Get all PDF files
    pdf_files = list(input_folder.glob("*.pdf"))

    if not pdf_files:
        print(f"No PDF files found in: {input_folder}")
        return

    print(f"\nFound {len(pdf_files)} PDF files")
    print(f"Output folder: {output_folder}\n")

    processed = 0
    failed = 0

    for pdf_path in pdf_files:
        output_path = output_folder / pdf_path.name
        print(f"Processing: {pdf_path.name}...", end=" ")

        if add_china_label_to_pdf(pdf_path, output_path):
            print("Done")
            processed += 1
        else:
            print("Failed")
            failed += 1

    print(f"\n{'='*50}")
    print(f"Completed: {processed} files processed")
    if failed:
        print(f"Failed: {failed} files")
    print(f"Output: {output_folder}")


def main():
    """Main entry point."""
    print("=" * 50)
    print("  Barcode 'Made in China' Label Tool")
    print("=" * 50)

    # Get folder path from user
    folder_input = input("\nEnter folder path containing barcode PDFs: ").strip()

    # Remove quotes if present (from drag-and-drop)
    folder_input = folder_input.strip("'\"")

    # Expand user home directory
    input_folder = Path(folder_input).expanduser()

    # Validate folder
    if not input_folder.exists():
        print(f"Error: Folder does not exist: {input_folder}")
        sys.exit(1)

    if not input_folder.is_dir():
        print(f"Error: Path is not a folder: {input_folder}")
        sys.exit(1)

    # Process the folder
    process_folder(input_folder)


if __name__ == "__main__":
    main()
