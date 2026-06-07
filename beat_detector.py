"""
Beat Detection Script for Alight Motion
Detects strong (●) and weak (○) beats in audio files
Supports MP3, M4A, WAV, and other common formats
"""

import librosa
import numpy as np
import sys
import os

def detect_beats(audio_file, output_file=None):
    """
    Detect beats in an audio file and classify them as strong or weak
    
    Args:
        audio_file: Path to the audio file
        output_file: Optional path for output file (defaults to audio_file_beats.txt)
    """
    
    print(f"Loading audio file: {audio_file}")
    print("This may take a moment...\n")
    
    try:
        # Load the audio file
        y, sr = librosa.load(audio_file, sr=None)
        duration = librosa.get_duration(y=y, sr=sr)
        
        print(f"✓ Audio loaded successfully")
        print(f"Duration: {int(duration // 60)}:{int(duration % 60):02d}")
        print(f"Sample rate: {sr} Hz\n")
        
        # Calculate tempo and beat frames
        tempo, beat_frames = librosa.beat.beat_track(y=y, sr=sr, units='frames')
        beat_times = librosa.frames_to_time(beat_frames, sr=sr)
        
        print(f"✓ Tempo detected: {tempo:.1f} BPM")
        print(f"✓ Found {len(beat_times)} beat markers\n")
        
        # Calculate onset strength for all beats
        onset_env = librosa.onset.onset_strength(y=y, sr=sr)
        
        # Get onset strength at each beat time
        beat_strengths = []
        for frame in beat_frames:
            if frame < len(onset_env):
                beat_strengths.append(onset_env[frame])
            else:
                beat_strengths.append(0)
        
        beat_strengths = np.array(beat_strengths)
        
        # Calculate threshold for strong vs weak beats
        # Strong beats are above 70th percentile
        # Weak beats are between 30th and 70th percentile
        strong_threshold = np.percentile(beat_strengths, 70)
        weak_threshold = np.percentile(beat_strengths, 30)
        
        # Classify beats
        results = []
        strong_count = 0
        weak_count = 0
        
        for time, strength in zip(beat_times, beat_strengths):
            if strength >= strong_threshold:
                results.append((time, '●', 'STRONG'))
                strong_count += 1
            elif strength >= weak_threshold:
                results.append((time, '○', 'WEAK'))
                weak_count += 1
        
        # Generate output
        output_lines = []
        output_lines.append("=" * 60)
        output_lines.append(f"BEAT DETECTION RESULTS")
        output_lines.append("=" * 60)
        output_lines.append(f"File: {os.path.basename(audio_file)}")
        output_lines.append(f"Duration: {int(duration // 60)}:{int(duration % 60):02d}")
        output_lines.append(f"BPM: {tempo:.1f}")
        output_lines.append(f"Total beats: {len(results)}")
        output_lines.append(f"Strong beats (●): {strong_count}")
        output_lines.append(f"Weak beats (○): {weak_count}")
        output_lines.append("=" * 60)
        output_lines.append("")
        output_lines.append("BEAT MARKERS:")
        output_lines.append("● = Strong beat (main percussion)")
        output_lines.append("○ = Weak beat (subtle percussion)")
        output_lines.append("")
        output_lines.append("-" * 60)
        
        for time, marker, beat_type in results:
            minutes = int(time // 60)
            seconds = time % 60
            output_lines.append(f"{minutes}:{seconds:06.3f}  {marker}  ({beat_type})")
        
        output_lines.append("-" * 60)
        output_lines.append("")
        output_lines.append("Copy these timestamps to use in Alight Motion!")
        
        # Print to console
        output_text = "\n".join(output_lines)
        print(output_text)
        
        # Save to file
        if output_file is None:
            base_name = os.path.splitext(audio_file)[0]
            output_file = f"{base_name}_beats.txt"
        
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(output_text)
        
        print(f"\n✓ Results saved to: {output_file}")
        
        return results
        
    except Exception as e:
        print(f"✗ Error: {str(e)}")
        print("\nMake sure:")
        print("1. The audio file exists and is readable")
        print("2. The file format is supported (MP3, WAV, M4A, etc.)")
        print("3. You have installed all required libraries")
        return None


def main():
    print("=" * 60)
    print("BEAT DETECTOR FOR ALIGHT MOTION")
    print("=" * 60)
    print()
    
    if len(sys.argv) < 2:
        print("Usage: python beat_detector.py <audio_file> [output_file]")
        print()
        print("Example:")
        print('  python beat_detector.py "my_song.mp3"')
        print('  python beat_detector.py "my_song.mp3" "beats_output.txt"')
        print()
        print("Supported formats: MP3, WAV, M4A, FLAC, OGG, and more")
        print()
        
        # Try to get file interactively
        audio_file = input("Enter audio file path (or drag and drop file here): ").strip('"').strip("'")
        if not audio_file or not os.path.exists(audio_file):
            print("✗ No valid file provided. Exiting.")
            return
    else:
        audio_file = sys.argv[1].strip('"').strip("'")
    
    output_file = sys.argv[2] if len(sys.argv) > 2 else None
    
    if not os.path.exists(audio_file):
        print(f"✗ Error: File not found: {audio_file}")
        return
    
    detect_beats(audio_file, output_file)
    
    print("\nPress Enter to exit...")
    input()


if __name__ == "__main__":
    main()
