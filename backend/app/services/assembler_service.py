import os
import logging
from moviepy import VideoFileClip, concatenate_videoclips, CompositeVideoClip

logger = logging.getLogger(__name__)

class AssemblerService:
    """
    Service for assembling multiple video clips
    """
    
    @staticmethod
    def concatenate_videos(video_paths: list, output_path: str, method="compose"):
        """
        Concatenates multiple videos into one
        """
        try:
            clips = [VideoFileClip(path) for path in video_paths]
            final_clip = concatenate_videoclips(clips, method=method)
            final_clip.write_videofile(output_path, codec="libx264", audio_codec="aac")
            
            for clip in clips:
                clip.close()
            final_clip.close()
            
            return output_path
        except Exception as e:
            logger.error(f"Error during concatenation: {e}")
            return None
    
    @staticmethod
    def add_watermark(video_path: str, watermark_path: str, output_path: str, position=("right", "bottom")):
        """
        Adds a watermark to the video
        """
        try:
            from moviepy import ImageClip
            
            video = VideoFileClip(video_path)
            watermark = ImageClip(watermark_path).with_duration(video.duration).with_resized(height=50)
            watermark = watermark.with_position(position).with_opacity(0.7)
            
            final = CompositeVideoClip([video, watermark])
            final.write_videofile(output_path, codec="libx264", audio_codec="aac")
            
            video.close()
            watermark.close()
            final.close()
            
            return output_path
        except Exception as e:
            logger.error(f"Error adding watermark: {e}")
            return video_path