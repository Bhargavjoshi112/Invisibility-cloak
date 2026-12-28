# Invisibility Cloak

A Harry Potter-inspired computer vision project that creates a real-time invisibility effect using Python and OpenCV.

The program detects a blue cloth through a webcam and replaces the detected region with a previously captured background, creating the illusion of invisibility.

## Features

- Real-time invisibility effect
- Blue colour detection using HSV colour space
- Image masking and background replacement
- Live webcam processing
- No trained machine learning model required

## Tech Stack

- Python
- OpenCV
- NumPy

## How It Works

1. Capture and store the background using the webcam.
2. Read live video frames from the camera.
3. Convert the frames from BGR to HSV colour space.
4. Detect the blue cloth using colour thresholds.
5. Create a mask to isolate the cloth.
6. Replace the masked region with the captured background.
7. Display the final output in real time.

## Installation

Install the required Python libraries:

```bash
pip install opencv-python numpy
```

## Usage

Run the Python program:

```bash
python main.py
```

- Keep the camera stationary.
- Move away while the background is being captured.
- Bring the blue cloth into the camera frame.
- Watch the cloth disappear in real time.

## Concepts Learned

- Computer Vision
- Digital Image Processing
- HSV and BGR Colour Spaces
- Colour Segmentation
- Image Masking
- Bitwise Operations
- Real-Time Video Processing

## Limitations

- Performance depends on lighting conditions.
- The camera must remain stationary.
- Other blue objects may also become invisible.
- The background should remain unchanged.

## Future Improvements

- Support for multiple cloak colours
- Dynamic background detection
- Improved colour segmentation
- Interactive graphical user interface
- Automatic cloak colour calibration

## Author

**Bhargav Joshi**

Developed as a hands-on project to explore computer
vision and understand real-time image processing
from scratch.

## Acknowledgements

Inspired by the invisibility cloak from the
Harry Potter universe.
