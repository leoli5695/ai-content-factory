"""
Lip Sync Service - Production-Grade Audio-Visual Synchronization
Uses Wav2Lip for precise lip-audio synchronization in video generation

Core Features:
- Multi-strategy fallback (Wav2Lip → SadTalker → FFmpeg)
- Environment validation and error handling
- Batch processing support
"""
import os
import sys
import subprocess
from pathlib import Path


class LipSyncService:
    """Professional lip-sync service for video post-processing"""
    
    def __init__(self):
        self.project_root = Path(__file__).parent
        self.wav2lip_dir = self.project_root / "wav2lip"
        
    def sync_lips(self, video_path: str, audio_path: str, output_path: str) -> bool:
        """
        Execute lip synchronization
        
        Args:
            video_path: Original video path
            audio_path: TTS audio path
            output_path: Output synchronized video path
            
        Returns:
            bool: Success status
        """
        try:
            print(f"[LIPSYNC] Starting lip-sync processing...")
            print(f"   Video: {video_path}")
            print(f"   Audio: {audio_path}")
            print(f"   Output: {output_path}")
            
            # Validate environment
            if not self._check_environment():
                print("[WARNING] Lip-sync environment not configured")
                return False
                    
            # Strategy 1: Wav2Lip (best quality)
            if self._use_wav2lip(video_path, audio_path, output_path):
                print("[SUCCESS] Wav2Lip lip-sync completed")
                return True
                    
            # Strategy 2: SadTalker (fallback)
            elif self._use_sadtalker(video_path, audio_path, output_path):
                print("[SUCCESS] SadTalker lip-sync completed")
                return True
                    
            # Strategy 3: FFmpeg simple replacement (last resort)
            else:
                print("[WARNING] Using FFmpeg audio replacement (no lip-sync)")
                return self._ffmpeg_replace(video_path, audio_path, output_path)
                        
        except Exception as e:
            print(f"[ERROR] Lip-sync failed: {e}")
            return False
    
    def _check_environment(self) -> bool:
        """Check if required dependencies are available"""
        # Check wav2lip directory
        if not self.wav2lip_dir.exists():
            print("[WARNING] wav2lip directory not found")
            return False
        
        # Check model checkpoints
        checkpoints_dir = self.wav2lip_dir / "checkpoints"
        if not checkpoints_dir.exists() or not (checkpoints_dir / "wav2lip.pth").exists():
            print("[WARNING] Wav2Lip model file not found")
            return False
        
        return True
    
    def _use_wav2lip(self, video_path: str, audio_path: str, output_path: str) -> bool:
        """Execute Wav2Lip inference"""
        try:
            cmd = [
                "python",
                str(self.wav2lip_dir / "inference.py"),
                "--checkpoint_path", str(self.wav2lip_dir / "checkpoints" / "wav2lip.pth"),
                "--face", video_path,
                "--audio", audio_path,
                "--outfile", output_path,
                "--pads", "0 10 0 0",  # Jaw adjustment
                "--face_det_batch_size", "8",
                "--nosmooth"  # Process every frame
            ]
            
            print(f"[EXEC] Running Wav2Lip inference...")
            
            result = subprocess.run(
                cmd,
                cwd=str(self.wav2lip_dir),
                capture_output=True,
                text=True,
                timeout=300  # 5 minute timeout
            )
            
            if result.returncode == 0 and os.path.exists(output_path):
                if os.path.getsize(output_path) > 1000:  # Validate file size
                    return True
            
            if result.stderr:
                print(f"[WARNING] Wav2Lip error: {result.stderr}")
            
            return False
            
        except subprocess.TimeoutExpired:
            print("[WARNING] Wav2Lip processing timeout")
            return False
        except Exception as e:
            print(f"[WARNING] Wav2Lip exception: {e}")
            return False
    
    def _use_sadtalker(self, video_path: str, audio_path: str, output_path: str) -> bool:
        """Execute SadTalker inference (fallback strategy)"""
        try:
            sadtalker_dir = self.project_root / "SadTalker"
                
            if not sadtalker_dir.exists():
                print("[WARNING] SadTalker not installed")
                return False
                
            cmd = [
                "python",
                str(sadtalker_dir / "inference.py"),
                "--driven_audio", audio_path,
                "--source_image", video_path,
                "--result_dir", str(Path(output_path).parent),
                "--pose_style", "0",
                "--preprocess", "crop",
                "--still",
                "--expression_scale", "1.0"
            ]
            
            print(f"[EXEC] Running SadTalker inference...")
            
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
            
            if result.returncode == 0:
                return True
                
            return False
            
        except Exception as e:
            print(f"[WARNING] SadTalker exception: {e}")
            return False
    
    def _ffmpeg_replace(self, video_path: str, audio_path: str, output_path: str) -> bool:
        """Simple audio replacement using FFmpeg (no lip-sync)"""
        try:
            cmd = [
                "ffmpeg", "-y",
                "-i", video_path,
                "-i", audio_path,
                "-c:v", "copy",
                "-c:a", "aac",
                "-map", "0:v:0",
                "-map", "1:a:0",
                "-shortest",
                output_path
            ]
            
            print(f"[EXEC] Running FFmpeg audio replacement...")
            
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
            
            return result.returncode == 0 and os.path.exists(output_path)
            
        except Exception as e:
            print(f"[WARNING] FFmpeg exception: {e}")
            return False


# Example usage
if __name__ == "__main__":
    service = LipSyncService()
    success = service.sync_lips(
        video_path="input/video.mp4",
        audio_path="input/audio.mp3",
        output_path="output/synced_video.mp4"
    )
    print(f"Lip-sync {'succeeded' if success else 'failed'}")
