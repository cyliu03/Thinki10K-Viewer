"""
Download Thingi10K Dataset
Optional script to download the full dataset from Hugging Face
"""

import os
from pathlib import Path

try:
    from huggingface_hub import snapshot_download
    HAS_HF = True
except ImportError:
    HAS_HF = False

# Output directory
OUTPUT_DIR = Path(r"e:\Thingi10K\stl_models")

def download_with_huggingface():
    """Download using huggingface-hub"""
    print("Downloading from Hugging Face...")
    print("This may take 30+ minutes depending on your connection.")
    print("Dataset size: ~35 GB")

    snapshot_download(
        repo_id="Thingi10K/Thingi10K",
        local_dir=OUTPUT_DIR,
        local_dir_use_symlinks=False,
        repo_type="dataset"
    )
    print(f"Download complete! Files saved to {OUTPUT_DIR}")


def download_manual():
    """Manual download instructions"""
    print("\n" + "=" * 60)
    print("Manual Download Instructions")
    print("=" * 60)
    print("""
The Thingi10K dataset can be downloaded from:

1. Hugging Face: https://huggingface.co/datasets/Thingi10K/Thingi10K
   - Click "Download" or use the huggingface-hub library
   - Install: pip install huggingface-hub
   - Run: huggingface-cli download Thingi10K/Thingi10K --local-dir e:\\Thingi10K\\stl_models

2. Direct download (if available):
   - Visit: https://ten-things.github.io/
   - Follow download instructions there

After downloading, extract files to: e:\\Thingi10K\\stl_models\\

Files should be named like: thingi10k_<UID>.stl
""")
    print("=" * 60)


def main():
    print("=" * 60)
    print("Thingi10K Dataset Downloader")
    print("=" * 60)
    print()

    # Check if directory already has files
    if OUTPUT_DIR.exists():
        stl_files = list(OUTPUT_DIR.glob("*.stl"))
        if stl_files:
            print(f"Found {len(stl_files)} STL files in {OUTPUT_DIR}")
            print("Skipping download. Use these existing files.")
            return

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    if HAS_HF:
        print("Hugging Face Hub library is installed.")
        print()
        response = input("Download full dataset (~35 GB)? [y/N]: ").strip().lower()
        if response == 'y':
            download_with_huggingface()
        else:
            download_manual()
    else:
        print("Hugging Face Hub library not installed.")
        print("Install with: pip install huggingface-hub")
        print()
        download_manual()

    print()
    print("After download, start the viewer:")
    print("  cd web_viewer")
    print("  python server.py")


if __name__ == '__main__':
    main()
