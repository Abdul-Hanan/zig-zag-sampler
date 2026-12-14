import os
import cv2
import numpy as np

def generate_synthetic_image(height=400, width=600):
    """Generates a synthetic test image with vibrant horizontal and vertical gradients."""
    img = np.zeros((height, width, 3), dtype=np.uint8)
    for y in range(height):
        for x in range(width):
            # Create a rich color pattern
            r = int(127.5 * (1 + np.sin(x / 50.0)))
            g = int(127.5 * (1 + np.cos(y / 50.0)))
            b = int(127.5 * (1 + np.sin((x + y) / 75.0)))
            img[y, x] = [b, g, r]  # OpenCV uses BGR
            
    # Draw some geometric markers to make the path sampling obvious
    cv2.rectangle(img, (50, 50), (width - 50, height - 50), (255, 255, 255), 2)
    cv2.circle(img, (width // 2, height // 2), 40, (0, 0, 255), -1)
    return img

def extract_zigzag_path(img, margin=10):
    """
    Extracts pixels along a vertical zig-zag path alternating between 
    the left and right edges (with an optional inset margin).
    """
    h, w, _ = img.shape
    left_x = margin
    right_x = w - 1 - margin
    
    path_pixels = []
    
    # Iterate row by row (or step by step) alternating sides
    for y in range(h):
        # Even rows go to the left edge, odd rows go to the right edge
        x = left_x if (y % 2 == 0) else right_x
        path_pixels.append(img[y, x])
        
    return np.array(path_pixels, dtype=np.uint8)

def main():
    print("Generating synthetic input image...")
    input_img = generate_synthetic_image(height=500, width=500)
    
    # Optional: save the input for reference
    cv2.imwrite("input_image.png", input_img)
    print("Saved input_image.png")

    print("Extracting zig-zag pixel profile...")
    profile_pixels = extract_zigzag_path(input_img, margin=20)
    
    # profile_pixels is shape (H, 3). We want to stretch this horizontally 
    # to create a continuous profile image (e.g., width = 1000 pixels).
    profile_height = 100
    target_width = 1000
    
    # Reshape to (1, H, 3) to use resize for horizontal stretching
    single_line = profile_pixels[np.newaxis, :, :]
    stretched_profile = cv2.resize(single_line, (target_width, profile_height), interpolation=cv2.INTER_NEAREST)
    
    output_filename = "zigzag_profile.png"
    cv2.imwrite(output_filename, stretched_profile)
    print(f"Successfully saved zig-zag profile gradient to {output_filename}")

if __name__ == "__main__":
    main()