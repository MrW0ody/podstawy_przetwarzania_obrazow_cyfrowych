import cv2
import numpy as np
import matplotlib.pyplot as plt
from urllib.request import urlopen

def load_remote_image(url):
    """Loads image from URL"""
    print(f"Loading image from: {url}")
    try:
        resp = urlopen(url)
        image = np.asarray(bytearray(resp.read()), dtype="uint8")
        image = cv2.imdecode(image, cv2.IMREAD_COLOR)
        # Convert from BGR (OpenCV) to RGB (matplotlib)
        image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        print(f"✓ Image loaded successfully! Dimensions: {image.shape}")
        return image
    except Exception as e:
        print(f"Error loading image: {e}")
        return None

def change_resolution(image, scale=0.5):
    """Changes image resolution by given scale"""
    width = int(image.shape[1] * scale)
    height = int(image.shape[0] * scale)
    dimensions = (width, height)
    return cv2.resize(image, dimensions, interpolation=cv2.INTER_AREA)

def convert_to_grayscale(image):
    """Converts color image to grayscale"""
    return cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)

def rotate_image(image, angle=90):
    """Rotates image by given angle (90, 180, 270)"""
    if angle == 90:
        return cv2.rotate(image, cv2.ROTATE_90_CLOCKWISE)
    elif angle == 180:
        return cv2.rotate(image, cv2.ROTATE_180)
    elif angle == 270:
        return cv2.rotate(image, cv2.ROTATE_90_COUNTERCLOCKWISE)
    else:
        print("Supported angles: 90, 180, 270")
        return image

def display_images(original_image, result_image):
    """Displays both images side by side"""
    plt.figure(figsize=(16, 8))
    
    # Original image
    plt.subplot(1, 2, 1)
    plt.imshow(original_image)
    plt.title('Original Image (Color)', fontsize=14, fontweight='bold')
    plt.axis('off')
    
    # Result image
    plt.subplot(1, 2, 2)
    plt.imshow(result_image, cmap='gray')
    plt.title('Result Image\n(Grayscale, 50% Resolution, Rotated 90°)', 
              fontsize=14, fontweight='bold')
    plt.axis('off')
    
    plt.tight_layout()
    plt.show()

def display_matrix(image, name="Image"):
    """Displays image matrix as array of numbers"""
    print(f"\n{'='*70}")
    print(f"IMAGE MATRIX: {name}")
    print(f"{'='*70}")
    print(f"Image dimensions: {image.shape}")
    print(f"Data type: {image.dtype}")
    print(f"Min value: {image.min()}, Max value: {image.max()}")
    print(f"\n{'-'*70}")
    print(f"Matrix fragment (first 15x15 pixels):")
    print(f"{'-'*70}")
    print(image[:15, :15])
    
    print(f"\n{'-'*70}")
    print(f"FULL RESULT IMAGE MATRIX:")
    print(f"{'-'*70}")
    print(image)
    print(f"{'='*70}\n")


def main():
    """Main program function"""
    print("=" * 70)
    print("IMAGE PROCESSING PROGRAM - REMOTE IMAGE VERSION")
    print("=" * 70)
    
    # Remote image URL
    url = "https://raw.githubusercontent.com/opencv/opencv/master/samples/data/lena.jpg"
    
    # Step 1: Load remote image
    print("\n" + "-" * 70)
    print("STEP 1: Loading remote image (urllib)")
    print("-" * 70)
    image = load_remote_image(url)
    
    if image is None:
        print("Failed to load image!")
        return
    
    # Step 2: Display original image
    print("\n" + "-" * 70)
    print("STEP 2: Displaying original image (matplotlib)")
    print("-" * 70)
    plt.figure(figsize=(10, 8))
    plt.imshow(image)
    plt.title('Original Image', fontsize=16, fontweight='bold')
    plt.axis('off')
    plt.tight_layout()
    plt.show()
    print("✓ Image displayed")
    
    # Step 3: Change resolution (reduce by 50%)
    print("\n" + "-" * 70)
    print("STEP 3: Changing resolution (reduce by 50%) - cv2.resize")
    print("-" * 70)
    print(f"Dimensions before: {image.shape}")
    reduced_image = change_resolution(image, scale=0.5)
    print(f"Dimensions after: {reduced_image.shape}")
    print(f"✓ Resolution changed")
    
    # Step 4: Convert to grayscale
    print("\n" + "-" * 70)
    print("STEP 4: Converting to grayscale (cv2.cvtColor)")
    print("-" * 70)
    print(f"Number of channels before: {reduced_image.shape[2]}")
    grayscale_image = convert_to_grayscale(reduced_image)
    print(f"Number of channels after: {len(grayscale_image.shape)} (grayscale)")
    print(f"✓ Image converted to grayscale")
    
    # Step 5: Rotate image by 90 degrees
    print("\n" + "-" * 70)
    print("STEP 5: Rotating image by 90 degrees (cv2.rotate)")
    print("-" * 70)
    print(f"Dimensions before rotation: {grayscale_image.shape}")
    result_image = rotate_image(grayscale_image, angle=90)
    print(f"Dimensions after rotation: {result_image.shape}")
    print(f"✓ Image rotated 90° clockwise")
    
    # Step 6: Display result image (comparison)
    print("\n" + "-" * 70)
    print("STEP 6: Displaying result image (matplotlib)")
    print("-" * 70)
    display_images(image, result_image)
    print("✓ Image comparison displayed")
    
    # Step 7: Display image matrix
    print("\n" + "-" * 70)
    print("STEP 7: Displaying image matrix (array of numbers)")
    print("-" * 70)
    display_matrix(result_image, "Result Image (grayscale, rotated)")
    
    print("\n" + "=" * 70)
    print("✓ PROCESSING COMPLETED SUCCESSFULLY!")
    print("=" * 70)
    print("\nSummary of operations performed:")
    print("  1. ✓ Loaded remote image (urllib)")
    print("  2. ✓ Displayed original image (matplotlib)")
    print("  3. ✓ Changed resolution - 50% (cv2)")
    print("  4. ✓ Converted to grayscale (cv2)")
    print("  5. ✓ Rotated by 90 degrees (cv2)")
    print("  6. ✓ Displayed result image (matplotlib)")
    print("  7. ✓ Displayed image matrix (numpy array)")
    print("=" * 70)


if __name__ == "__main__":
    main()
