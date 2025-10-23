import os
import base64
import mimetypes


def encode_file_to_base64(file_path: str) -> str:
    """
    Reads a file (e.g., .svg, .png) and returns its Base64-encoded
    string wrapped in a proper Data URI format:
      data:<mime_type>;base64,<encoded>
    """
    # Guess the MIME type (e.g., image/png, image/svg+xml)
    mime_type, _ = mimetypes.guess_type(file_path)

    # Fallback if MIME type detection fails
    if mime_type is None:
        mime_type = "application/octet-stream"

    with open(file_path, "rb") as f:
        encoded_bytes = base64.b64encode(f.read())
        encoded_str = encoded_bytes.decode("utf-8")

    # Return full Data URI
    return f"data:{mime_type};base64,{encoded_str}"


def save_base64_to_file(base64_string: str, output_path: str):
    """
    Saves a Base64 (Data URI) string to a text file.
    """
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(base64_string)


def process_folder(input_folder: str, output_folder: str):
    """
    Loops through all .svg and .png files in the given folder,
    encodes each one as a Data URI Base64 string, and saves them as .txt files.
    """
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    for filename in os.listdir(input_folder):
        file_path = os.path.join(input_folder, filename)
        if not os.path.isfile(file_path):
            continue

        # Only handle SVG or PNG
        if filename.lower().endswith((".svg", ".png")):
            print(f"Encoding {filename}...")

            # Convert to Base64 Data URI
            base64_data_uri = encode_file_to_base64(file_path)

            # Create output filename
            name, _ = os.path.splitext(filename)
            output_file = os.path.join(output_folder, f"{name}.txt")

            # Save Base64 text
            save_base64_to_file(base64_data_uri, output_file)

            print(f"→ Saved Base64 Data URI to {output_file}")

    print("✅ All done!")


if __name__ == "__main__":
    # Change these paths as needed
    INPUT_FOLDER = "images"  # e.g., ./images/
    OUTPUT_FOLDER = "encoded"  # e.g., ./encoded/

    process_folder(INPUT_FOLDER, OUTPUT_FOLDER)
