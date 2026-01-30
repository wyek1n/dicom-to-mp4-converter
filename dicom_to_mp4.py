#!/usr/bin/env python3
"""
DICOM to MP4 Converter
Converts each DICOM file in the specified directory to MP4 video format.
"""

import os
import sys
import pydicom
import numpy as np
import cv2
from pathlib import Path


def read_dicom_file(filepath):
    """Read DICOM file and return pixel data."""
    try:
        ds = pydicom.dcmread(filepath)
        pixel_array = ds.pixel_array

        # Apply rescale slope and intercept if available
        if hasattr(ds, 'RescaleSlope') and hasattr(ds, 'RescaleIntercept'):
            pixel_array = pixel_array * float(ds.RescaleSlope) + float(ds.RescaleIntercept)

        return pixel_array, ds
    except Exception as e:
        print(f"Error reading {filepath}: {e}")
        return None, None


def normalize_to_uint8(pixel_array):
    """Normalize pixel array to 0-255 range for video encoding."""
    # Clip to reasonable range and normalize
    pixel_array = np.clip(pixel_array, pixel_array.min(), pixel_array.max())
    pixel_array = ((pixel_array - pixel_array.min()) /
                   (pixel_array.max() - pixel_array.min()) * 255).astype(np.uint8)
    return pixel_array


def dicom_to_mp4(dicom_path, output_path, fps=10, duration_per_frame=0.5):
    """
    Convert DICOM file to MP4 video.

    Args:
        dicom_path: Path to DICOM file
        output_path: Path for output MP4 file
        fps: Frames per second for video
        duration_per_frame: Duration in seconds for each frame (for single-frame DICOM)
    """
    pixel_array, ds = read_dicom_file(dicom_path)

    if pixel_array is None:
        return False

    # Normalize pixel data
    pixel_array = normalize_to_uint8(pixel_array)

    # Handle multi-frame vs single-frame DICOM
    if len(pixel_array.shape) == 3:
        # Multi-frame DICOM
        num_frames = pixel_array.shape[0]
        height, width = pixel_array.shape[1], pixel_array.shape[2]
    elif len(pixel_array.shape) == 2:
        # Single-frame DICOM - repeat frame to create video
        height, width = pixel_array.shape
        num_frames = int(fps * duration_per_frame)
        pixel_array = np.repeat(pixel_array[np.newaxis, ...], num_frames, axis=0)
    else:
        print(f"Unexpected pixel array shape in {dicom_path}: {pixel_array.shape}")
        return False

    # Get frame dimensions
    if len(pixel_array.shape) == 3:
        num_frames, height, width = pixel_array.shape
    else:
        print(f"Cannot process shape: {pixel_array.shape}")
        return False

    # Create video writer
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    video_writer = cv2.VideoWriter(str(output_path), fourcc, fps, (width, height), isColor=False)

    # Write frames
    for i in range(num_frames):
        frame = pixel_array[i]
        video_writer.write(frame)

    video_writer.release()
    print(f"Created: {output_path} ({num_frames} frames, {width}x{height})")
    return True


def main():
    """Main function to process all DICOM files in directory."""
    # Input and output directories
    input_dir = Path('/Users/wyek1n/Desktop/DICOM')
    output_dir = Path('/Users/wyek1n/Desktop/DICOM_mp4_output')
    output_dir.mkdir(exist_ok=True)

    # Find potential DICOM files
    dicom_files = []
    for f in sorted(input_dir.iterdir()):
        if f.is_file():
            # Try to read as DICOM
            try:
                pydicom.dcmread(f, stop_before_pixels=True)
                dicom_files.append(f)
            except:
                # Not a DICOM file
                pass

    if not dicom_files:
        print("No DICOM files found in directory")
        return

    print(f"Found {len(dicom_files)} DICOM files")
    print(f"Input directory: {input_dir.absolute()}")
    print(f"Output directory: {output_dir.absolute()}\n")

    success_count = 0
    for dicom_file in dicom_files:
        output_filename = f"{dicom_file.name}.mp4"
        output_path = output_dir / output_filename

        if dicom_to_mp4(dicom_file, output_path):
            success_count += 1

    print(f"\nConversion complete: {success_count}/{len(dicom_files)} files converted")
    print(f"\nMP4 files saved to: {output_dir.absolute()}")


if __name__ == "__main__":
    main()
