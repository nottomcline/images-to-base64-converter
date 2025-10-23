# Image to Base64 Converter

This Python script converts image files (specifically `.png` and `.svg`) into Base64-encoded Data URIs and saves them as text files.

## How It Works

The script reads image files from a specified input folder, encodes them into a `data:<mime_type>;base64,<encoded_string>` format, and saves each encoded string into a corresponding `.txt` file in an output folder.

## Setup

1.  **Create Folders:**
    Before running the script, you need to create two folders in the same directory as the script:
    *   `images`: This is where you will place the image files you want to convert.
    *   `encoded`: This is where the script will save the output `.txt` files.

2.  **Add Images:**
    Place your `.png` and `.svg` image files into the `images` folder.

## Usage

Once you have set up the folders and added your images, you can run the script from your terminal:

```bash
python encode_images_to_base64.py
```

The script will then process all the `.png` and `.svg` files in the `images` folder and save the Base64-encoded strings into the `encoded` folder. For example, an image named `my_image.png` will be converted and saved as `my_image.txt`.
