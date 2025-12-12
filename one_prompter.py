class OneArchvizPrompter:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "system_prompt": ("STRING", {"multiline": True, "default": ""}),
                "scene_description": ("STRING", {"multiline": True, "default": ""}),
                "entourage": ("STRING", {"multiline": True, "default": ""}),
                "lighting_atmosphere": ("STRING", {"multiline": True, "default": ""}),
                "system_prompt_enabled": ("BOOLEAN", {"default": True}),
                "scene_description_enabled": ("BOOLEAN", {"default": True}),
                "entourage_enabled": ("BOOLEAN", {"default": True}),
                "lighting_atmosphere_enabled": ("BOOLEAN", {"default": True}),
            }
        }
    
    RETURN_TYPES = ("STRING", "STRING", "STRING")
    RETURN_NAMES = ("combined_prompt", "active_scene", "active_entourage")
    FUNCTION = "combine_prompts"
    CATEGORY = "One Archviz Pack"
    
    def combine_prompts(self, system_prompt, scene_description, entourage, lighting_atmosphere,
                       system_prompt_enabled, scene_description_enabled, entourage_enabled, lighting_atmosphere_enabled):
        active_parts = []
        
        if system_prompt_enabled and system_prompt.strip():
            active_parts.append(system_prompt.strip())
        if scene_description_enabled and scene_description.strip():
            active_parts.append(scene_description.strip())
        if entourage_enabled and entourage.strip():
            active_parts.append(entourage.strip())
        if lighting_atmosphere_enabled and lighting_atmosphere.strip():
            active_parts.append(lighting_atmosphere.strip())
        
        combined_prompt = ",\n".join(active_parts)
        active_scene = scene_description.strip() if scene_description_enabled else ""
        active_entourage = entourage.strip() if entourage_enabled else ""
        
        return (combined_prompt, active_scene, active_entourage)


