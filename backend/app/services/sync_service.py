import os
import subprocess
from app.utils.logger import logger

class SyncService:
    def __init__(self, gpu_provider):
        self.device = gpu_provider.get_device()
        self.lp_root = os.path.join(os.getcwd(), "app", "services", "LivePortrait")
        self.script_path = os.path.join(self.lp_root, "inference.py")

    async def sync_face_to_audio(self, video_path, audio_path):
        output_dir = os.path.join(os.getcwd(), "app", "static", "tmp")
        
        command = [
            "python", self.script_path,
            "--source", video_path,
            "--audio", audio_path,
            "--output_dir", output_dir,
            "--flag_lip_sync",
            "--device", "0"
        ]
        
        logger.info(f"Starting lip sync process...")
        
        result = subprocess.run(command, cwd=self.lp_root, capture_output=True, text=True)
        
        if result.returncode != 0:
            logger.error(f"LivePortrait error: {result.stderr}")
            raise Exception("Lip sync failed.")
            
        return os.path.join(output_dir, "final_video_with_audio.mp4")