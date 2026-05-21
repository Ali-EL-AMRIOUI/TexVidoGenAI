import torch
from diffusers import WanPipeline
import asyncio
from concurrent.futures import ThreadPoolExecutor

class VideoService:
    def __init__(self, gpu_provider):
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.model_id = "Wan-AI/Wan2.1-T2V-1.3B-Diffusers"
        
        print("\n==================================================")
        print("SAFETY MODE: FAST CHUNK BY CHUNK PROCESSING")
        print("==================================================")
        
        self.pipe = WanPipeline.from_pretrained(
            self.model_id,
            torch_dtype=torch.float16
        )
        self.pipe.enable_sequential_cpu_offload()
        self.executor = ThreadPoolExecutor(max_workers=1)

    def _run_chunk(self, prompt: str, num_frames: int):
        return self.pipe(
            prompt=prompt,
            negative_prompt="blurry, distorted, low quality, glitch, static",
            num_frames=num_frames,
            height=320,
            width=512,
            num_inference_steps=30,
            guidance_scale=6.0
        ).frames[0]

    async def generate_monolithic_video(self, prompt: str, duration_sec: int = 3):
        print(f"\nExecuting POST request for {duration_sec} seconds...")
        
        all_frames = []
        frames_needed = int(duration_sec * 16)
        loop = asyncio.get_running_loop()
        
        micro_chunk = 5
        counter = 1
        
        while len(all_frames) < frames_needed:
            print(f"GPU working: Micro-block {counter} ({len(all_frames)}/{frames_needed} frames generated)...")
            
            chunk_frames = await loop.run_in_executor(
                self.executor,
                self._run_chunk,
                prompt,
                micro_chunk
            )
            
            all_frames.extend(chunk_frames)
            counter += 1
            
            if torch.cuda.is_available():
                torch.cuda.empty_cache()
                
        print(f"Done! {len(all_frames)} frames ready for export.")
        return all_frames[:frames_needed]