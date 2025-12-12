class OneArchvizDetailer:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "material_type": (["Concrete/Stone", "Wood/Veneer", "Glass/Metal", "Fabric/Upholstery"],),
                "quality_level": (["High Detail", "Standard Detail", "Subtle Detail"],),
            }
        }
    
    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("detail_prompt",)
    FUNCTION = "generate_detail_prompt"
    CATEGORY = "One Archviz Pack"
    
    def generate_detail_prompt(self, material_type, quality_level):
        quality_modifiers = {
            "High Detail": "hyperdetailed, cinematic quality, ultra-realistic",
            "Standard Detail": "detailed, high quality, realistic",
            "Subtle Detail": "subtle details, refined quality, elegant",
        }
        
        material_descriptions = {
            "Concrete/Stone": "concrete and stone textures with natural variations, surface imperfections, and realistic material properties",
            "Wood/Veneer": "wood and veneer surfaces with natural grain patterns, knots, and authentic wood texture",
            "Glass/Metal": "glass and metal surfaces with accurate reflections, transparency, and metallic sheen",
            "Fabric/Upholstery": "fabric and upholstery materials with realistic texture, weave patterns, and fabric drape",
        }
        
        quality_prefix = quality_modifiers.get(quality_level, "")
        material_desc = material_descriptions.get(material_type, material_type.lower())
        
        detail_prompt = f"{quality_prefix} {material_desc}".strip()
        return (detail_prompt,)


