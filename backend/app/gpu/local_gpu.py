import torch
import uuid
import os
import logging
from diffusers import WanPipeline
from diffusers.utils import export_to_video

logger = logging.getLogger(__name__)

class LocalGPUProvider:
    def __init__(self):
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        logger.info(f"🚀 Initialisation de Wan2.1 en mode PLEINE PUISSANCE sur {self.device}...")
        
        # 1. Chargement optimisé pour Windows natif
        self.pipe = WanPipeline.from_pretrained(
            "Wan-AI/Wan2.1-T2V-1.3B-Diffusers",
            torch_dtype=torch.bfloat16,   # Précision idéale pour RTX 4000
            low_cpu_mem_usage=True,       # Chargement propre sans pic de RAM
            use_safetensors=True
        )
        
        # 2. Gestion intelligente de la mémoire pour RTX 4090 Laptop (16Go VRAM)
        if self.device == "cuda":
            # Envoie le modèle sur le GPU de manière optimale
            self.pipe.to(self.device)
            # Découpage léger de l'attention si jamais les résolutions sont grandes
            self.pipe.enable_attention_slicing(slice_size="max")
            
            # Optimisations TensorCore de la RTX 4090
            torch.backends.cuda.matmul.allow_tf32 = True
            torch.backends.cudnn.benchmark = True
        else:
            self.pipe.to("cpu")
            
        logger.info("✅ Modèle Wan2.1 chargé avec succès sur le GPU")
    
    def get_device(self):
        return self.device

    def clear_cache(self):
        if self.device == "cuda":
            torch.cuda.empty_cache()
            torch.cuda.ipc_collect()
    
    def generate(self, prompt: str, duration: int):
        video_dir = "app/static/videos"
        os.makedirs(video_dir, exist_ok=True)
        
        # Le modèle Wan2.1 est calibré pour du 8 fps
        num_frames = duration * 8
        logger.info(f"🎬 Génération vidéo lancée: {prompt} ({num_frames} frames)")
        
        with torch.inference_mode():
            output = self.pipe(
                prompt=prompt,
                num_frames=num_frames,
                num_inference_steps=25,
                guidance_scale=7.0,
            )
            frames = output.frames[0]
        
        # Génération d'un nom de fichier unique et sauvegarde
        filename = f"video_{uuid.uuid4().hex[:8]}.mp4"
        output_path = os.path.join(video_dir, filename)
        export_to_video(frames, output_path, fps=8)
        
        # Nettoyage immédiat de la mémoire après génération
        self.clear_cache()
        
        logger.info(f"✅ Vidéo sauvegardée avec succès: {output_path}")
        
        return {
            "status": "success",
            "video_url": f"/static/videos/{filename}"
        }

def get_gpu_info():
    if torch.cuda.is_available():
        free, total = torch.cuda.mem_get_info()
        return {"status": "CUDA", "vram_free": round(free / 1e9, 2)}
    return {"status": "CPU", "vram_free": 0}