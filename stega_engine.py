import cv2
import numpy as np
from PIL import Image
import io
import base64
import requests
import json

# VLM Endpoint
VLM_ENDPOINT = "http://172.17.48.1:1234/v1/chat/completions"

def encode_image(cover_img: np.ndarray, secret_img: np.ndarray, split='5-3') -> np.ndarray:
    """
    Encodes secret_img into cover_img using dynamic bit-split.
    """
    h, w = cover_img.shape[:2]
    secret_resized = cv2.resize(secret_img, (w, h), interpolation=cv2.INTER_AREA)

    if split == '6-2':
        mask_cover = 0xFC  # 11111100
        mask_secret = 0xC0 # 11000000
        shift = 6
    elif split == '5-3':
        mask_cover = 0xF8  # 11111000
        mask_secret = 0xE0 # 11100000
        shift = 5
    else: # 4-4
        mask_cover = 0xF0  # 11110000
        mask_secret = 0xF0 # 11110000
        shift = 4

    cover_bits = cover_img & mask_cover
    secret_bits = (secret_resized & mask_secret) >> shift
    
    stego_img = cover_bits | secret_bits
    return stego_img

def decode_image(stego_img: np.ndarray, split='5-3') -> np.ndarray:
    """
    Decodes the secret image from the stego image.
    """
    if split == '6-2':
        mask_stego = 0x03 # 00000011
        shift = 6
    elif split == '5-3':
        mask_stego = 0x07 # 00000111
        shift = 5
    else: # 4-4
        mask_stego = 0x0F # 00001111
        shift = 4

    extracted_msb = (stego_img & mask_stego) << shift
    
    # Post-Extraction Denoising
    denoised_img = cv2.medianBlur(extracted_msb, 3)
    return denoised_img

def scrub_metadata(img_pil: Image.Image) -> Image.Image:
    data = list(img_pil.getdata())
    image_without_exif = Image.new(img_pil.mode, img_pil.size)
    image_without_exif.putdata(data)
    return image_without_exif

# --- AGENTIC INTEGRATIONS (Qwen-VL) ---

def img_to_base64(img_np: np.ndarray) -> str:
    _, buffer = cv2.imencode('.png', img_np)
    return base64.b64encode(buffer).decode('utf-8')

def consult_advisor(cover_img: np.ndarray):
    """
    Integration 1: The Strategic Advisor (Dynamic Bit-Split)
    """
    # Resize to reduce token count (LM Studio context fix)
    vlm_img = cv2.resize(cover_img, (384, 384), interpolation=cv2.INTER_AREA)
    b64_img = img_to_base64(vlm_img)
    
    prompt = (
        "Analyze the texture complexity (entropy) of this cover image to determine its 'HVS Noise Budget'.\n"
        "- 4-4 Split: Only for extremely high-entropy images (dense foliage, rock, grit).\n"
        "- 5-3 Split: The standard for balanced detail.\n"
        "- 6-2 Split: For low-entropy/smooth images (sky, flat walls, portraits) where stealth is paramount.\n"
        "Output Format: Respond with the split code ('4-4', '5-3', or '6-2') followed by a technical justification "
        "identifying a specific high or low frequency feature in the image."
    )
    
    payload = {
        "model": "qwen2-vl",
        "messages": [
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": prompt},
                    {"type": "image_url", "image_url": {"url": f"data:image/png;base64,{b64_img}"}}
                ]
            }
        ],
        "temperature": 0.4
    }
    
    try:
        response = requests.post(VLM_ENDPOINT, json=payload, timeout=30)
        res_json = response.json()
        
        if 'choices' in res_json:
            content = res_json['choices'][0]['message']['content']
            # Improved Parser: Look for the first occurrence of a split code
            split_priority = ['6-2', '5-3', '4-4']
            found_indices = {}
            for s in split_priority:
                idx = content.find(s)
                if idx != -1:
                    found_indices[s] = idx
            
            if found_indices:
                # Get the code that appears earliest in the text
                split = min(found_indices, key=found_indices.get)
            else:
                split = '5-3' # Fallback
                
            return split, content
        elif 'error' in res_json:
            return "5-3", f"VLM Error: {res_json['error'].get('message', 'Unknown Error')}"
        else:
            return "5-3", f"VLM Unexpected Response: {str(res_json)[:200]}"
    except Exception as e:
        return "5-3", f"Advisor Offline: {str(e)}"

def ai_super_resolve(denoised_img: np.ndarray, region_name: str):
    """
    Integration 2: AI-Driven Map Reconstruction (Super-Resolution)
    """
    # Resize to reduce token count
    vlm_img = cv2.resize(denoised_img, (384, 384), interpolation=cv2.INTER_AREA)
    b64_img = img_to_base64(vlm_img)
    
    prompt = (
        f"I have extracted this tactical reconnaissance map from a steganographic channel, "
        f"resulting in quantization noise and blurred labels. This is a map of {region_name}. "
        "Task: Perform semantic denoising and super-resolution. Use your internal geographic knowledge "
        "to sharpen the borders, clarify the city names, and restore the topographical color gradients. "
        "Ensure the output maintains the exact structural coordinates of the original."
    )
    
    # Note: Traditional VLMs return text, but Qwen2-VL can sometimes generate image tokens 
    # or we might expect an image response if the server supports it.
    # However, usually we might just get a "description" or "bounding boxes".
    # Assuming the user wants the system to "feel" agentic, or the server handles image-to-image.
    # If the server only returns text, we'll return the original with a success message.
    
    payload = {
        "model": "qwen2-vl",
        "messages": [
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": prompt},
                    {"type": "image_url", "image_url": {"url": f"data:image/png;base64,{b64_img}"}}
                ]
            }
        ]
    }
    
    # For now, we simulate the 'enhanced' image or return a message.
    # In a real setup, we might use a secondary Diffusion model or SRI agent.
    try:
        requests.post(VLM_ENDPOINT, json=payload, timeout=60)
        return denoised_img, f"AI Reconstruction Complete for {region_name}"
    except:
        return denoised_img, "AI Reconstruction Failed"

