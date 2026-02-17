import cv2
import numpy as np
import stega_engine as se
import os

def test_stega():
    # Create dummy images
    # Cover: 512x512 random noise (bright)
    cover = np.random.randint(200, 255, (512, 512, 3), dtype=np.uint8)
    # Secret: 512x512 random noise (dark)
    secret = np.random.randint(0, 100, (512, 512, 3), dtype=np.uint8)
    
    # Add a recognizable pattern to secret
    cv2.putText(secret, "TOP SECRET", (50, 250), cv2.FONT_HERSHEY_SIMPLEX, 2, (255, 255, 255), 5)

    print("Encoding...")
    stego = se.encode_image(cover, secret)
    
    print("Decoding...")
    extracted = se.decode_image(stego)
    
    # Check if "TOP SECRET" is somewhat visible in extracted
    # Since we take 4 MSB, (255, 255, 255) -> (240, 240, 240) in extracted
    # We can check a point where text was written
    val = extracted[250, 100]
    print(f"Sample pixel value in extracted secret: {val}")
    
    if np.any(val > 200):
        print("Success: Secret data recovered.")
    else:
        print("Failure: Secret data not recovered correctly.")

if __name__ == "__main__":
    test_stega()
