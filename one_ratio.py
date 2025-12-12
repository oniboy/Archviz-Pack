class OneArchvizRatio:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "format": (["16:9", "9:16", "4:5", "1:1", "4:3"],),
                "base_resolution": ("INT", {"default": 1024, "min": 64, "max": 8192, "step": 8}),
                "multiplier": ("FLOAT", {"default": 1.0, "min": 0.1, "max": 10.0, "step": 0.1}),
            }
        }
    
    RETURN_TYPES = ("INT", "INT")
    RETURN_NAMES = ("width", "height")
    FUNCTION = "calculate_dimensions"
    CATEGORY = "One Archviz Pack"
    
    def calculate_dimensions(self, format, base_resolution, multiplier):
        ratios = {
            "16:9": (16, 9),
            "9:16": (9, 16),
            "4:5": (4, 5),
            "1:1": (1, 1),
            "4:3": (4, 3),
        }
        
        width_ratio, height_ratio = ratios[format]
        
        # Calculate dimensions based on ratio
        width = base_resolution * width_ratio / height_ratio * multiplier
        height = base_resolution * multiplier
        
        # Round to nearest integer
        width = round(width)
        height = round(height)
        
        # Ensure dimensions are divisible by 8
        width = (width // 8) * 8
        height = (height // 8) * 8
        
        # Ensure minimum size of 8
        width = max(8, width)
        height = max(8, height)
        
        return (int(width), int(height))


