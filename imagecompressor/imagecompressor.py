from PIL import Image
import os


def compress_image_to_target_size(input_path, output_path, target_size_kb):
    """
    Compresses an image file until its size is at or below the target_size_kb.
    """
    # Convert KB to bytes
    target_size_bytes = target_size_kb * 1024

    # Start with a high quality and progressively reduce it
    quality = 90

    try:
        # Open the image
        img = Image.open(input_path)

        # Ensure the image is in RGB format for JPEG saving
        if img.mode != 'RGB':
            img = img.convert('RGB')

        print(f"Original size: {os.path.getsize(input_path) / 1024:.2f} KB")

        while quality > 5:  # Stop before quality gets too low (e.g., 5)
            # Save the image with the current quality setting
            img.save(output_path, "JPEG", quality=quality)

            # Check the size of the saved file
            current_size_bytes = os.path.getsize(output_path)
            current_size_kb = current_size_bytes / 1024

            print(f"  - Quality {quality}: Size {current_size_kb:.2f} KB")

            if current_size_bytes <= target_size_bytes:
                print("\nCompression successful!")
                print(f"Final size: {current_size_kb:.2f} KB (Target: {target_size_kb} KB)")
                return True

            # Reduce quality for the next iteration
            quality -= 5

            # If the loop finishes and the target is not met
        print("\nCould not reach the target size even with low quality.")
        print(f"Lowest size achieved: {current_size_kb:.2f} KB (Target: {target_size_kb} KB)")
        return False

    except FileNotFoundError:
        print(f"Error: Input file not found at {input_path}")
        return False
    except Exception as e:
        print(f"An error occurred: {e}")
        return False


# --- Configuration ---
# Your original file is 'VastoRLabs.jpg'
input_file = "nomaan-proj.png"

# Choose a name for the compressed file
output_file = "nomaan-proj_compressed.jpg"

# Set your target size
target_kb = 800
# ---------------------

# Run the compression function
compress_image_to_target_size(input_file, output_file, target_kb)