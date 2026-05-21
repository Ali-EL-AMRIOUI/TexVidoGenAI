import asyncio
from app.services.video_service import VideoService
from app.services.audio_service import AudioService
from app.services.assembler_service import AssemblerService
from app.gpu.local_gpu import LocalGPUProvider
from app.utils.logger import logger

async def process_video_job(job_id, prompt):
    gpu_provider = LocalGPUProvider()
    
    try:
        # 1. Initialisation des services
        video_service = VideoService(gpu_provider)
        audio_service = AudioService()
        assembler = AssemblerService()

        # 2. Génération de l'Audio (F5-TTS) - Fondamental pour le timing
        logger.info(f"[{job_id}] Génération de la voix...")
        audio_path = await audio_service.generate_voice(prompt, duration=20)

        # 3. Génération de la Vidéo (Wan2.1)
        logger.info(f"[{job_id}] Génération des frames Wan2.1 (20s)...")
        video_frames = await video_service.generate_monolithic_video(prompt, duration_sec=20)

        # 4. Assemblage Final (Fusion Audio + Vidéo)
        logger.info(f"[{job_id}] Assemblage final...")
        output_path = assembler.merge(video_frames, audio_path, job_id)

        logger.info(f"✅ Vidéo prête : {output_path}")
        return output_path

    except Exception as e:
        logger.error(f"❌ Erreur lors du job {job_id}: {str(e)}")
    finally:
        gpu_provider.clear_cache()