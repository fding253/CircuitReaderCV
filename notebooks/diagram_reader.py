import cv2
import numpy as np
from typing import List, Tuple
from matplotlib import pyplot as plt

# AI generated
def detect_lines(image_path) -> List[Tuple[int, int, int, int]]:
    """
    Detect lines in a circuit diagram image.
    
    Args:
        image: Path to the circuit diagram image
        
    Returns:
        List of lines as tuples (x1, y1, x2, y2)
    """
    # Read the image
    image = cv2.imread(image_path)
    if image is None:
        raise ValueError(f"Could not load image from {image_path}")
    
    # Convert to grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Apply morphological operations to connect broken lines
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (5, 5))
    dilated = cv2.dilate(gray, kernel, iterations=2)
    
    # Apply edge detection
    edges = cv2.Canny(dilated, 100, 200)
    
    # Use Hough Line Transform to detect lines
    line_threshold = 80
    line_min_len = 40
    maxLineGap = 15
    lines = cv2.HoughLinesP(
        edges,
        rho=1,
        theta=np.pi/180,
        # threshold=50,
        threshold=line_threshold,
        # minLineLength=30,
        minLineLength=line_min_len,
        maxLineGap=maxLineGap
    )
    print('line detection threshold:', str(line_threshold))
    print('line min length: ', str(line_min_len))
    print('max line gap: ', str(maxLineGap))
    
    # Convert to list of tuples
    detected_lines = []
    if lines is not None:
        for line in lines:
            x1, y1, x2, y2 = line[0]
            detected_lines.append((x1, y1, x2, y2))
    
    return detected_lines

# AI generated
def draw_and_save_detected_lines(image_path: str, output_path: str) -> None:
    """
    Detect and visualize lines in a circuit diagram.
    
    Args:
        image_path: Path to input circuit diagram
        output_path: Path to save the output image with detected lines
    """
    image = cv2.imread(image_path)
    lines = detect_lines(image_path)
    
    # Draw detected lines on the image
    for x1, y1, x2, y2 in lines:
        cv2.line(image, (x1, y1), (x2, y2), (0, 255, 0), 2)
    
    # Save the result
    cv2.imwrite(output_path, image)
    print(f"Output saved to {output_path}")

def draw_and_show_detected_lines(image_path: str) -> None:
    """
    Detect and visualize lines in a circuit diagram.
    
    Args:
        image_path: Path to input circuit diagram
    """
    image = cv2.imread(image_path)
    lines = detect_lines(image_path)
    
    # Draw detected lines on the image
    for x1, y1, x2, y2 in lines:
        cv2.line(image, (x1, y1), (x2, y2), (0, 255, 0), 2)
    
    # Display the result
    # cv2.imshow('Line Detection', image)
    plt.imshow(image)
    # plt.title('my picture')
    plt.xticks([]), plt.yticks([])
    plt.show()
    # return image
    # print(f"Output saved to {output_path}")

# Example usage
if __name__ == "__main__":
    # input_image = "digitizeHCD_circuit_8.jpg"
    # output_image = "digitizeHCD_circuit_8_lines.jpg"
    
    input_image = "C10_D1_P1.jpg"
    output_image = "C10_D1_P1_lines.jpg"
    
    lines = detect_lines(input_image)
    print(f"Detected {len(lines)} lines")
    
    draw_and_save_detected_lines(input_image, output_image)