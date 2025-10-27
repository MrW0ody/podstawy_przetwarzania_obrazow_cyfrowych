# Digital Image Processing Basics

A simple program for image processing in Python.

## Features

The program performs the following tasks:
1. ✅ Load raster image (remote) using `urllib`
2. ✅ Display image using `matplotlib`
3. ✅ Change resolution (reduce by 50%)
4. ✅ Convert to grayscale using `cv2`
5. ✅ Rotate image by 90 degrees
6. ✅ Display result image
7. ✅ Display image matrix as array of numbers

## Requirements

- Python 3.7 or newer
- opencv-python
- numpy
- matplotlib
- Pillow

## Installation

1. Create a virtual environment (recommended):
```bash
python -m venv .venv
```

2. Activate the virtual environment:
   - **Windows (PowerShell)**:
     ```bash
     .venv\Scripts\Activate.ps1
     ```
   - **Windows (CMD)**:
     ```bash
     .venv\Scripts\activate
     ```
   - **Linux/Mac**:
     ```bash
     source .venv/bin/activate
     ```

3. Install required libraries:
```bash
pip install -r requirements.txt
```

## Running the Program

```bash
python image_processing.py
```

## Usage

The program automatically performs all processing operations:
- Displays the original image
- Reduces resolution by 50%
- Converts to grayscale
- Rotates 90 degrees clockwise
- Displays comparison of original and processed image
- Displays the pixel matrix of the result image

## Project Structure

```
podstawy_przetwarzania_obrazow_cyfrowych/
│
├── image_processing.py     # Main program script
├── requirements.txt        # List of required libraries
└── README.md              # Project documentation
```

## Functions in the Program

- `load_remote_image(url)` - loads image from URL
- `change_resolution(image, scale)` - changes image resolution
- `convert_to_grayscale(image)` - converts to grayscale
- `rotate_image(image, angle)` - rotates image by given angle (90, 180, 270°)
- `display_images(...)` - displays image comparison
- `display_matrix(image)` - displays pixel matrix
