class OneArchvizAtmosphere:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "lighting_preset": (["Golden Hour", "Blue Hour", "Overcast Day", "Studio Lighting", "Night Scene"],),
            }
        }
    
    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("atmosphere_prompt",)
    FUNCTION = "generate_atmosphere_prompt"
    CATEGORY = "One Archviz Pack"
    
    def generate_atmosphere_prompt(self, lighting_preset):
        prompts = {
            "Golden Hour": "warm, soft lighting with long shadows, golden hues, cinematic golden hour atmosphere, warm sunlight filtering through windows",
            "Blue Hour": "cool, soft lighting with deep blue tones, serene atmosphere, twilight ambiance, subtle blue-tinted illumination",
            "Overcast Day": "diffused, soft lighting with muted colors, overcast sky, even natural illumination, gentle shadows",
            "Studio Lighting": "controlled, even lighting with minimal shadows, professional studio setup, clean and balanced illumination",
            "Night Scene": "dark environment with artificial lighting, illuminated windows, night ambiance, warm interior lights contrasting with dark exterior",
        }
        
        atmosphere_prompt = prompts.get(lighting_preset, lighting_preset)
        return (atmosphere_prompt,)


