import os
from f5_tts.api import F5TTS

class AudioService:
    def __init__(self):
        self.model = F5TTS()
        self.output_dir = "app/static/tmp/"

    async def generate_voice(self, text, duration=20):
        output_path = os.path.join(self.output_dir, f"audio_{os.urandom(4).hex()}.wav")
        
 
        self.model.infer(
            gen_text=text,
            output_file=output_path
        )
        return output_path