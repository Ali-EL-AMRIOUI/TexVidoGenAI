import logging
import re

logger = logging.getLogger(__name__)

class PromptService:
    """
    Service for improving and enriching user prompts
    """
    
    QUALITY_KEYWORDS = [
        "cinematic", "highly detailed", "8k", "smooth motion",
        "professional lighting", "sharp focus", "vibrant colors"
    ]
    
    MOTION_KEYWORDS = [
        "fluid movement", "natural motion", "dynamic action",
        "slow motion"
    ]
    
    @classmethod
    def enhance_prompt(cls, prompt: str, add_motion: bool = True, add_quality: bool = True) -> str:
        """
        Enhances the prompt for better video generation
        """
        enhanced = prompt.strip()
        
        if add_quality:
            enhanced += ", " + ", ".join(cls.QUALITY_KEYWORDS)
        
        if add_motion:
            enhanced += ", " + ", ".join(cls.MOTION_KEYWORDS)
        
        logger.info(f"Original prompt: {prompt}")
        logger.info(f"Enhanced prompt: {enhanced}")
        
        return enhanced
    
    @classmethod
    def french_to_english(cls, prompt: str) -> str:
        """
        Basic French to English translation
        """
        translations = {
            "chat": "cat",
            "chien": "dog",
            "voiture": "car",
            "rue": "street",
            "ville": "city",
            "personne": "person",
            "femme": "woman",
            "homme": "man",
            "qui court": "running",
            "qui marche": "walking",
            "qui parle": "talking",
            "beau": "beautiful",
            "ciel": "sky",
            "mer": "ocean",
            "soleil": "sun",
            "nuit": "night",
            "jour": "day",
        }
        
        result = prompt.lower()
        for fr, en in translations.items():
            result = result.replace(fr, en)
        
        if result != prompt.lower():
            logger.info(f"Translation: {prompt} -> {result}")
            return result
        return prompt
    
    @classmethod
    def extract_style(cls, prompt: str) -> dict:
        """
        Extracts style information from the prompt
        """
        styles = {
            "cinematic": "cinematic" in prompt.lower(),
            "realistic": "realistic" in prompt.lower() or "realiste" in prompt.lower(),
            "anime": "anime" in prompt.lower(),
            "cartoon": "cartoon" in prompt.lower(),
            "dark": "dark" in prompt.lower() or "sombre" in prompt.lower(),
            "bright": "bright" in prompt.lower() or "lumineux" in prompt.lower(),
        }
        
        return styles
    
    @classmethod
    def build_video_prompt(cls, user_input: str, style: str = "cinematic") -> str:
        """
        Builds a complete prompt for video generation
        """
        base_prompt = user_input.strip()
        
        base_prompt = cls.french_to_english(base_prompt)
        
        if style == "cinematic":
            base_prompt += ", cinematic shot, professional grade"
        elif style == "realistic":
            base_prompt += ", photorealistic, natural lighting"
        
        final_prompt = cls.enhance_prompt(base_prompt)
        
        return final_prompt