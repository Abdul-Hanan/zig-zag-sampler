# zig-zag-sampler

Extracts an alternating left-right pixel profile from images into a gradient.

## Overview

`zig-zag-sampler` loads a static color image, traces a vertical path that alternates back and forth between the left and right edges row by row, and samples the pixels along that path. It then stretches those collected pixels horizontally to produce a continuous linear color gradient profile representing the zig-zag sweep.

Designed for headless execution, it saves all outputs directly to disk without requiring a display or GUI.

## Requirements

- Python 3.7+
- NumPy
- OpenCV (Headless)

## Installation

1. Clone or download this repository.
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Project

Execute the main script:
```bash
python main.py
```

This will automatically:
1. Generate a synthetic test image (`input_image.png`).
2. Sample pixels along the alternating left-right vertical zig-zag path.
3. Render and save the stretched horizontal profile gradient (`zigzag_profile.png`).