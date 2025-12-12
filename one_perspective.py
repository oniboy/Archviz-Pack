import torch
import numpy as np
from PIL import Image

class OneArchvizPerspectiveCorrector:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "image": ("IMAGE",),
                "correction_strength": ("FLOAT", {"default": 0.0, "min": -0.5, "max": 0.5, "step": 0.01}),
                "resampling_filter": (["BILINEAR", "BICUBIC"],),
            }
        }
    
    RETURN_TYPES = ("IMAGE",)
    RETURN_NAMES = ("corrected_image",)
    FUNCTION = "correct_perspective"
    CATEGORY = "One Archviz Pack"
    
    def correct_perspective(self, image, correction_strength, resampling_filter):
        # Map filter names to PIL constants
        resampling_filters = {
            "BILINEAR": Image.BILINEAR,
            "BICUBIC": Image.BICUBIC,
        }
        
        filter_mode = resampling_filters[resampling_filter]
        
        # Process each image in the batch
        # ComfyUI images are in BHWC format (batch, height, width, channels)
        corrected_images = []
        for img in image:
            # img is in HWC format (height, width, channels)
            # Convert tensor to numpy array
            img_np = img.cpu().numpy()
            
            # Ensure values are in [0, 1] range
            img_np = np.clip(img_np, 0.0, 1.0)
            
            # Convert to uint8
            img_np = (img_np * 255.0).astype(np.uint8)
            
            # Convert to PIL Image (already in HWC format)
            pil_image = Image.fromarray(img_np)
            width, height = pil_image.size
            
            # Apply vertical perspective shear transformation
            # correction_strength controls the vertical perspective correction
            # Positive values shift top, negative values shift bottom
            # This creates a keystone correction effect
            
            if abs(correction_strength) > 0.001:  # Only apply if there's a meaningful correction
                # Define the 8 coefficients for perspective transformation
                # Format: [a, b, c, d, e, f, g, h]
                # This creates a vertical perspective shear where horizontal position
                # shifts based on vertical position
                coeffs = [
                    1.0,  # a - horizontal scale
                    correction_strength,  # b - horizontal shear based on y (creates vertical perspective)
                    0.0,  # c - horizontal translation
                    0.0,  # d - vertical shear based on x
                    1.0,  # e - vertical scale
                    0.0,  # f - vertical translation
                    0.0,  # g - perspective factor x
                    0.0,  # h - perspective factor y
                ]
                
                # Apply perspective transformation
                corrected_pil = pil_image.transform(
                    (width, height),
                    Image.PERSPECTIVE,
                    coeffs,
                    filter_mode,
                    fillcolor=(0, 0, 0) if pil_image.mode == 'RGB' else 0
                )
            else:
                corrected_pil = pil_image
            
            # Convert back to numpy array
            corrected_np = np.array(corrected_pil).astype(np.float32) / 255.0
            
            # Convert to tensor (already in HWC format)
            corrected_tensor = torch.from_numpy(corrected_np)
            corrected_images.append(corrected_tensor)
        
        # Concatenate batch
        result = torch.stack(corrected_images, dim=0)
        return (result,)

