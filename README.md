# Wallpaper Viewer in Python (Tkinter + Pillow)

This is a simple GUI-based wallpaper viewer built using Python’s Tkinter library for the interface and Pillow (PIL) for image handling. The application cycles through images stored in a "Wallpapers" folder and displays them in a window. Users can click a "Next" button to rotate through the images in the folder, and the program will automatically handle any number of images.

## Features

- **Dynamic Image Loading**: Automatically loads all images from a specified folder (e.g., "Wallpapers").
- **Image Display**: Shows each image one at a time on the Tkinter window.
- **Image Resizing**: Images are resized to fit the window (300x400 pixels by default).
- **Cycling Through Images**: A "Next" button allows users to cycle through the images infinitely (loops back after the last image).
- **Easy Folder Expansion**: Add new images to the "Wallpapers" folder, and the program will include them without code changes.

## How It Works

1. The program lists all files in the "Wallpapers" folder.
2. It opens each image, resizes it, and stores it in an array of Tkinter-compatible images.
3. It displays the first image by default.
4. Each click of the "Next" button will show the next image in the array.
5. It uses a modulo operation to cycle back to the first image after the last one.

## Prerequisites

- Python 3.x
- Tkinter (usually comes pre-installed with Python)
- Pillow (`pip install pillow`)

## How to Run

1. Clone or download the repository.
2. Ensure you have a folder named `Wallpapers` in the same directory as the script.
3. Place your images (PNG, JPG, or JPEG) inside the `Wallpapers` folder.
4. Run the Python script:
   ```bash
   python your_script_name.py
