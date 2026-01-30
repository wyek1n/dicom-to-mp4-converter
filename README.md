# DICOM to MP4 Converter

A Python tool to convert DICOM medical imaging files to MP4 video format.

## Features

- Converts DICOM files to MP4 video format
- Handles both single-frame and multi-frame DICOM images
- Applies medical imaging standard normalization (RescaleSlope/RescaleIntercept)
- Automatic pixel data normalization to 8-bit grayscale
- Batch processing of all DICOM files in a directory

## Requirements

- Python 3.x
- pydicom
- numpy
- opencv-python

## Installation

Install the required dependencies:

```bash
pip3 install pydicom numpy opencv-python
```

## Usage

1. Clone or download this repository
2. Edit the `input_dir` and `output_dir` paths in `dicom_to_mp4.py` to match your directories
3. Run the script:

```bash
python3 dicom_to_mp4.py
```

The script will:
- Scan the input directory for DICOM files
- Convert each DICOM file to an MP4 video
- Save the output videos to the specified output directory

## Video Specifications

- Resolution: Matches original DICOM image dimensions
- Frame rate: 10 fps
- Format: MP4 (mp4v codec)
- Color: Grayscale (8-bit)

## Example Output

```
Found 22 DICOM files
Input directory: /path/to/dicom/files
Output directory: /path/to/output

Created: /path/to/output/00000001.mp4 (26 frames, 512x512)
Created: /path/to/output/00000002.mp4 (57 frames, 512x512)
...
Conversion complete: 22/22 files converted
```

## License

MIT License

## Author

Created for medical imaging format conversion tasks.
