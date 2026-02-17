# Project Maya: Aegis - Secure Tactical Steganography

**Project Maya** is a high-security steganography platform designed for covert communication in defense and national security contexts. It allows field operatives to hide high-value tactical assets (maps, coordinates, mission briefs) within seemingly innocent "civilian" images, ensuring a Low Probability of Detection (LPD) over public or contested networks.

---

## 🚀 Key Features

- **Agentic Steganography**: Integrates Vision Language Models (Qwen-VL) to analyze "HVS Noise Budget" and suggest optimal bit-split ratios based on image entropy.
- **Dynamic Bit-Slicing**: Supports selectable bit-depth ratios (4-4, 5-3, 6-2) to balance between extraction quality and visual stealth.
- **AI Super-Resolution**: Uses agentic reasoning to semantically denoise and reconstruct low-bit tactical maps, restoring clarity to labels and topographical features.
- **Metadata Scrubbing**: Automatically strips EXIF data (GPS, timestamps, device info) to eliminate digital footprints.
- **Lossless Pipeline**: Utilizes PNG format for transmission to prevent compression artifacts from corrupting hidden payloads.
- **Dual Interface**:
  - **Command Dashboard**: A modern, high-fidelity web interface (FastAPI + Vanilla JS) for real-time operations.
  - **Tactical Aegis**: A Streamlit-based diagnostic tool for pipeline visualization and rapid prototyping.

---

## 🛠️ Technology Stack

- **Backend**: Python 3.10+, FastAPI, Uvicorn.
- **Image Processing**: OpenCV, NumPy, Pillow.
- **Frontend**: Vanilla HTML5, CSS3 (Modern Dark Grid Aesthetics), JavaScript (ES6+).
- **AI Integration**: Qwen2-VL (via VLM Endpoint) for strategic advisement and semantic reconstruction.
- **Metrics**: SSIM (Structural Similarity Index), PSNR (Peak Signal-to-Noise Ratio).

---

## 📁 Project Structure

- `app.py`: Main FastAPI server handling API routes for AI advice and reconstruction.
- `stega_engine.py`: Core logic module containing encoding/decoding algorithms and VLM integrations.
- `main.py`: Streamlit entry point for the "Aegis" visualization dashboard.
- `index.html`: Primary web interface structure.
- `script.js`: Frontend logic for image handling, API calls, and UI transitions.
- `style.css`: Premium dark-mode styling with glassmorphism and grid animations.
- `PRD.txt`: Project Requirements Document detailing functional and technical specifications.
- `requirements.txt`: Python dependencies.

---

## 🧪 Technical Logic: Dynamic Bit-Slicing

The system operates on the principle of bit-plane fusion. The **Cover Image**'s least significant bits (LSBs) are replaced by the **Secret Asset**'s most significant bits (MSBs).

### Bit-Split Ratios

1. **6-2 Split**: 6 MSBs for Cover, 2 MSBs for Secret. Highest stealth, lower secret resolution. Best for smooth images (e.g., sky).
2. **5-3 Split**: 5 MSBs for Cover, 3 MSBs for Secret. The standard for balanced detail and stealth.
3. **4-4 Split**: 4 MSBs for Cover, 4 MSBs for Secret. Highest secret resolution, risk of visible "banding" in the cover. Best for high-entropy images (e.g., foliage).

**Formula**:
`Stego = (Cover & Mask_Cover) | (Secret_Resized & Mask_Secret) >> Shift`

---

## 🚦 How to Run

### 1. Backend (FastAPI)

```bash
# Install dependencies
pip install -r requirements.txt

# Start the API server
python app.py
```

The application will be available at `http://localhost:8001`.

### 2. Tactical Aegis (Streamlit)

```bash
streamlit run main.py
```

---

## 🛰️ Future Roadmap

- **Quantum-Safe Encryption**: AES-256 pre-encryption of secret data before bit-plane injection.
- **Neural Steganography**: Implementing SteganoGAN for even higher payload capacity without visual distortion.
- **Geofenced Decryption**: Allowing extraction only when the device is within specific GPS coordinates.
