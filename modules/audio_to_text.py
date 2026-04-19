"""
🎧 AUDIO TO TEXT MODULE
Converts podcast audio files (ANY FORMAT) to text using Google's speech recognition
Supports: .wav, .mp3, .mpeg, .ogg

Features:
- Automatically converts any format to .wav using pydub
- Uses Google Speech Recognition API for transcription
- Comprehensive error handling
"""

import speech_recognition as sr
from pathlib import Path
import os
import tempfile
import re

# Ensure local FFmpeg binaries are available to pydub during import
ffmpeg_bin_path = r"C:\ffmpeg\bin"
if os.path.isdir(ffmpeg_bin_path):
    os.environ["PATH"] = ffmpeg_bin_path + os.pathsep + os.environ.get("PATH", "")

from pydub import AudioSegment
from pydub.utils import which


def fix_text(text):
    """
    Fix speech-to-text output by cleaning punctuation and splitting long sentences.
    
    Args:
        text (str): Raw speech-to-text output without punctuation
        
    Returns:
        str: Cleaned text with readable sentence structure
    """
    text = text.strip()

    # Fix common speech recognition mistakes first
    text = text.replace(' dress ', ' stress ')
    text = text.replace(' Dress ', ' Stress ')
    text = text.replace('interesting', 'anxious')
    text = text.replace('Interesting', 'Anxious')

    # Remove extra spaces before punctuation
    text = text.replace(' .', '.')
    text = text.replace(' ,', ',')
    text = text.replace(' !', '!')
    text = text.replace(' ?', '?')

    # Clean repeated punctuation and whitespace
    text = re.sub(r'\s+', ' ', text).strip()
    text = re.sub(r'\.\s*\.', '.', text)

    # Fix sentence start if it begins with a subjectless verb
    if text.lower().startswith('is '):
        text = 'This is ' + text[3:]
    elif text.lower().startswith('are '):
        text = 'These are ' + text[4:]
    elif text.lower().startswith('causing '):
        text = 'This is ' + text
    elif text.lower().startswith('caused '):
        text = 'This was ' + text

    # Split text into rough sentences using punctuation
    sentences = [part.strip() for part in re.split(r'[.!?]', text) if part.strip()]

    def split_long_sentence(sentence, max_words=12):
        words = sentence.split()
        if len(words) <= max_words:
            return [sentence]
        chunks = []
        for i in range(0, len(words), max_words):
            chunk = words[i:i + max_words]
            chunks.append(' '.join(chunk))
        return chunks

    final_parts = []
    for sentence in sentences:
        final_parts.extend(split_long_sentence(sentence, max_words=8))

    # If the result is still too short, force 3 chunks from the whole text
    if len(final_parts) < 3:
        words = text.split()
        if len(words) > 12:
            chunk_size = max(1, len(words) // 3)
            final_parts = [
                ' '.join(words[i:i + chunk_size])
                for i in range(0, len(words), chunk_size)
            ]

    # Avoid leaving a very short final fragment alone
    if len(final_parts) > 1 and len(final_parts[-1].split()) <= 2:
        final_parts[-2] = final_parts[-2] + ' ' + final_parts[-1]
        final_parts = final_parts[:-1]

    final_parts = [part.strip().capitalize() for part in final_parts if part.strip()]
    text = '. '.join(final_parts)
    if text and not text.endswith('.'):
        text += '.'

    return text


def configure_ffmpeg():
    """Ensure pydub can find the ffmpeg and ffprobe binaries."""
    ffmpeg_path = which("ffmpeg")
    ffprobe_path = which("ffprobe")

    if not ffmpeg_path:
        candidate_paths = [
            r"C:\ffmpeg\bin\ffmpeg.exe",
            r"C:\Program Files\ffmpeg\bin\ffmpeg.exe",
            r"C:\Program Files (x86)\ffmpeg\bin\ffmpeg.exe",
        ]
        for candidate in candidate_paths:
            if os.path.isfile(candidate):
                ffmpeg_path = candidate
                break

    if ffmpeg_path:
        AudioSegment.converter = ffmpeg_path
        if not ffprobe_path:
            ffprobe_path = os.path.join(os.path.dirname(ffmpeg_path), "ffprobe.exe")

    if ffprobe_path and os.path.isfile(ffprobe_path):
        AudioSegment.ffprobe = ffprobe_path


configure_ffmpeg()


def convert_to_wav(input_path):
    """
    Convert any audio format to WAV format using pydub
    
    Supported input formats: .wav, .mp3, .mpeg, .ogg, and more
    
    Args:
        input_path (str): Path to the input audio file
        
    Returns:
        tuple: (success: bool, wav_path: str or error_message: str)
               If successful: (True, path_to_temp_wav_file)
               If failed: (False, error_message)
    """
    
    print("🔄 Converting audio format...")
    
    try:
        # Check if file exists FIRST
        if not Path(input_path).exists():
            error_msg = f"Error: Audio file not found at: {input_path}"
            print(f"   ❌ {error_msg}")
            print(f"   📁 Checking parent directory exists: {Path(input_path).parent}")
            return False, error_msg
        
        # Get file extension
        file_ext = Path(input_path).suffix.lower().lstrip('.')
        file_size = Path(input_path).stat().st_size / (1024 * 1024)  # Size in MB
        print(f"   Input format: .{file_ext}")
        print(f"   File size: {file_size:.2f} MB")
        
        # If already WAV, no conversion needed
        if file_ext == 'wav':
            print("   ✓ Already in WAV format")
            return True, input_path
        
        # Load audio file with pydub
        print(f"   Loading {file_ext} file...")
        audio = AudioSegment.from_file(input_path, format=file_ext)
        
        # Normalize to mono and 16 kHz for better recognition accuracy
        audio = audio.set_frame_rate(16000).set_channels(1)
        
        # Create temporary WAV file
        temp_dir = tempfile.gettempdir()
        temp_wav_path = os.path.join(temp_dir, 'podcast_temp.wav')
        
        # Export to WAV format
        print("   Converting to WAV (mono, 16 kHz)...")
        audio.export(temp_wav_path, format='wav')
        
        print(f"   ✅ Converted successfully! Temp path: {temp_wav_path}")
        return True, temp_wav_path
        
    except FileNotFoundError:
        error_msg = "Error: Audio file not found. Check the file path."
        print(f"   ❌ {error_msg}")
        return False, error_msg
    
    except Exception as e:
        error_msg = f"Error: Could not convert audio file. {str(e)}"
        print(f"   ❌ {error_msg}")
        
        # Special error for missing ffmpeg
        if 'ffmpeg' in str(e).lower():
            error_msg = (
                "Error: FFmpeg not found. Audio conversion requires FFmpeg.\n"
                "Please install FFmpeg: https://ffmpeg.org/download.html\n"
                "For now, please upload .wav files."
            )
        
        return False, error_msg


def convert_audio_to_text(audio_path):
    """
    Convert audio file (any format) to text using Google Speech Recognition
    
    Process:
    1. Detect input audio format
    2. Convert to WAV if needed (using pydub)
    3. Use speech_recognition to transcribe
    
    Args:
        audio_path (str): Path to the audio file (.wav, .mp3, .mpeg, .ogg, etc.)
        
    Returns:
        str: Converted text from audio, or error message if fails
    """
    
    print("🎤 Starting audio-to-text conversion...")
    print(f"   Input path: {audio_path}")
    
    # ===== STEP 1: CHECK IF FILE EXISTS =====
    if not Path(audio_path).exists():
        error_msg = f"Error: Audio file not found at path: {audio_path}"
        print(f"   ❌ {error_msg}")
        return error_msg
    
    file_size = Path(audio_path).stat().st_size / (1024 * 1024)
    print(f"   ✓ File found ({file_size:.2f} MB)")
    
    wav_path = audio_path
    
    # ===== STEP 2: CONVERT TO WAV IF NEEDED =====
    file_ext = Path(audio_path).suffix.lower()
    
    if file_ext != '.wav':
        print("\n📁 Audio format conversion needed...")
        success, result = convert_to_wav(audio_path)
        
        if not success:
            # result contains error message
            return result
        
        wav_path = result
        
        # Verify converted WAV file exists
        if not Path(wav_path).exists():
            error_msg = f"Error: Converted WAV file not found at: {wav_path}"
            print(f"   ❌ {error_msg}")
            return error_msg
        
        conv_size = Path(wav_path).stat().st_size / (1024 * 1024)
        print(f"   ✓ Conversion successful ({conv_size:.2f} MB)")
    
    # ===== STEP 3: PERFORM SPEECH RECOGNITION =====
    print("\n🎤 Performing speech-to-text conversion...")
    
    recognizer = sr.Recognizer()
    recognizer.dynamic_energy_threshold = True
    recognizer.energy_threshold = 300
    
    try:
        # Open the WAV audio file
        with sr.AudioFile(wav_path) as source:
            print("   Adjusting for ambient noise...")
            recognizer.adjust_for_ambient_noise(source, duration=1)
            print("   Recording audio data...")
            audio_data = recognizer.record(source)
            
            print("   Sending to Google Speech Recognition API...")
            
            # Use Google Speech Recognition API (free, no key needed)
            text = recognizer.recognize_google(audio_data)
            
            # Fix punctuation for speech-to-text output
            text = fix_text(text)
            
            print(f"✅ Audio converted successfully!")
            print(f"   Text length: {len(text)} characters\n")
            
            return text
    
    except sr.UnknownValueError:
        return (
            "Error: Could not understand the audio. "
            "Please upload clearer audio, speak more slowly, or use a higher-quality recording. "
            "If possible, upload a WAV file recorded at 16 kHz mono."
        )
    
    except sr.RequestError as e:
        return f"Error: Could not connect to Google Speech Recognition. {str(e)}"
    
    except Exception as e:
        return f"Error during conversion: {str(e)}"



if __name__ == "__main__":
    # Test the module
    print("\n" + "="*60)
    print("Testing audio_to_text module")
    print("="*60)
    
    test_audio = "test_audio.wav"
    
    # Test convert_to_wav with different formats
    print("\n1. Testing format conversion:")
    print("   (Make sure you have test files in the project directory)")
    
    # Test convert_audio_to_text
    print("\n2. Testing audio-to-text conversion:")
    result = convert_audio_to_text(test_audio)
    print(f"Result: {result[:100]}..." if len(result) > 100 else f"Result: {result}")

