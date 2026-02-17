# Project Maya:

Project Maya is a secure steganography platform designed for national defense scenarios. It uses a 4-4 bit-plane slicing technique to hide tactical assets within benign cover images.

## Features

- **Tactical Encoder:** Hide high-resolution maps or briefs within civilian images.
- **Secure Transport:** Metadata scrubbing (EXIF removal) and lossless PNG generation.
- **Command Decoder:** Extract hidden intel with post-extraction denoising and SSIM verification.
- **LPD Communication:** Low probability of detection through visual or basic algorithmic scans.

## Tech Stack

- **Frontend:** Streamlit
- **Processing:** OpenCV, NumPy, Pillow
- **Metrics:** Scikit-Image (SSIM)
- **Deployment:** Docker

## How to Run

### Locally

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the Streamlit app:
   ```bash
   streamlit run main.py
   ```

### Using Docker

1. Build the image:
   ```bash
   docker build -t project-maya .
   ```
2. Run the container:
   ```bash
   docker run -p 8501:8501 project-maya
   ```

## Usage

1. **Tab 1 (Tactical Entry):** Upload a cover image and a secret image. Click "Execute Maya".
2. **Tab 2 (The Wire):** View the stego-image as it appears on the wire. Click "Simulate Transfer".
3. **Tab 3 (Command Center):** Click "Analyze Received Image" to reveal the hidden tactical asset.
