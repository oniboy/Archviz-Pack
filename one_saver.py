import os
import json
from datetime import datetime
import folder_paths
from PIL import Image
from PIL.PngImagePlugin import PngInfo # <--- THIS IS THE FIX
import numpy as np

class OneSmartSaver:
    def __init__(self):
        self.output_dir = folder_paths.get_output_directory()
        self.type = "output"
    
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "images": ("IMAGE",),
                "project_name": ("STRING", {"default": "Archviz_Project"}),
                "stage": (["Draft", "Review", "Final", "Experiment"],),
                "date_folder": ("BOOLEAN", {"default": True}),
            },
            "hidden": {
                "prompt": "PROMPT",
                "extra_pnginfo": "EXTRA_PNGINFO"
            }
        }
    
    RETURN_TYPES = ()
    FUNCTION = "save_images"
    OUTPUT_NODE = True
    CATEGORY = "One Archviz Pack"
    
    def save_images(self, images, project_name, stage, date_folder, prompt=None, extra_pnginfo=None):
        # Build filename prefix
        filename_prefix = f"{project_name}_{stage}"
        
        # Determine output folder
        if date_folder:
            date_str = datetime.now().strftime("%Y-%m-%d")
            output_folder = os.path.join(self.output_dir, project_name, stage, date_str)
        else:
            output_folder = os.path.join(self.output_dir, project_name, stage)
        
        # Create output folder if it doesn't exist
        os.makedirs(output_folder, exist_ok=True)
        
        # Get save image path using ComfyUI's utility
        full_output_folder, filename, counter, subfolder, filename_prefix = folder_paths.get_save_image_path(
            filename_prefix, output_folder, images[0].shape[1], images[0].shape[0]
        )
        
        results = []
        for image in images:
            # Convert tensor to PIL Image
            # ComfyUI images are in HWC format (height, width, channels) when iterating
            i = 255. * image.cpu().numpy()
            img = Image.fromarray(np.clip(i, 0, 255).astype(np.uint8))
            
            # Prepare metadata
            metadata = None
            try:
                import args
                if not args.disable_metadata:
                    metadata = PngInfo()
                    if prompt is not None:
                        metadata.add_text("prompt", json.dumps(prompt))
                    if extra_pnginfo is not None:
                        for x in extra_pnginfo:
                            metadata.add_text(x, json.dumps(extra_pnginfo[x]))
            except:
                # If args is not available, still try to add metadata
                metadata = PngInfo()
                if prompt is not None:
                    metadata.add_text("prompt", json.dumps(prompt))
                if extra_pnginfo is not None:
                    for x in extra_pnginfo:
                        metadata.add_text(x, json.dumps(extra_pnginfo[x]))
            
            # Generate filename with counter
            file = f"{filename}_{counter:05}.png"
            filepath = os.path.join(full_output_folder, file)
            
            # Save image
            img.save(filepath, pnginfo=metadata, compress_level=4)
            
            results.append({
                "filename": file,
                "subfolder": subfolder,
                "type": self.type
            })
            
            counter += 1
        
        return {"ui": {"images": results}}

