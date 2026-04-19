"""
🔍 DIAGNOSTIC TEST SCRIPT
Run this to check if your system is set up correctly

Usage:
  python diagnostic.py
"""

import os
import sys
from pathlib import Path

def print_header(title):
    """Print a formatted header"""
    print("\n" + "="*60)
    print(f"  {title}")
    print("="*60)

def check_python_version():
    """Check Python version"""
    print_header("🐍 PYTHON VERSION")
    print(f"Version: {sys.version}")
    print(f"Executable: {sys.executable}")
    
    if sys.version_info >= (3, 8):
        print("✅ Python 3.8+ (required)")
    else:
        print("❌ Python < 3.8 (upgrade needed)")

def check_packages():
    """Check if required packages are installed"""
    print_header("📦 REQUIRED PACKAGES")
    
    packages = [
        'flask',
        'speech_recognition',
        'pydub',
        'nltk',
        'textblob',
        'numpy'
    ]
    
    for pkg in packages:
        try:
            __import__(pkg)
            print(f"✅ {pkg}")
        except ImportError:
            print(f"❌ {pkg} - NOT INSTALLED")
            print(f"   Fix: pip install {pkg}")

def check_uploads_folder():
    """Check if uploads folder exists and is writable"""
    print_header("📁 UPLOADS FOLDER")
    
    uploads_path = Path('uploads')
    
    if uploads_path.exists():
        print(f"✅ Uploads folder exists: {uploads_path.absolute()}")
    else:
        print(f"❌ Uploads folder missing: {uploads_path.absolute()}")
        print("   Creating it now...")
        os.makedirs(uploads_path, exist_ok=True)
        print("   ✅ Created!")
    
    # Check if writable
    test_file = uploads_path / "test_write.txt"
    try:
        test_file.write_text("test")
        test_file.unlink()
        print("✅ Folder is writable")
    except:
        print("❌ Folder is NOT writable - check permissions!")

def check_ffmpeg():
    """Check if FFmpeg is installed"""
    print_header("🎬 FFMPEG (for .mp3/.ogg conversion)")
    
    try:
        import subprocess
        result = subprocess.run(['ffmpeg', '-version'], capture_output=True, text=True, timeout=5)
        if result.returncode == 0:
            print("✅ FFmpeg is installed")
            lines = result.stdout.split('\n')
            print(f"   {lines[0]}")
        else:
            print("❌ FFmpeg found but returned error")
    except FileNotFoundError:
        print("❌ FFmpeg NOT found in PATH")
        print("   Install from: https://ffmpeg.org/download.html")
        print("   Windows: choco install ffmpeg")
        print("   Mac: brew install ffmpeg")
        print("   Linux: sudo apt-get install ffmpeg")
    except Exception as e:
        print(f"❌ Could not check FFmpeg: {e}")

def check_ntlk_data():
    """Check if NLTK data is downloaded"""
    print_header("📚 NLTK DATA")
    
    try:
        import nltk
        from nltk.tokenize import sent_tokenize
        
        # Try to use NLTK to see if data is available
        sent_tokenize("Test sentence.")
        print("✅ NLTK 'punkt' tokenizer available")
    except LookupError:
        print("❌ NLTK data not found")
        print("   Downloading...")
        import nltk
        nltk.download('punkt')
        nltk.download('stopwords')
        print("   ✅ Downloaded!")
    except Exception as e:
        print(f"❌ Error checking NLTK: {e}")

def check_app_file():
    """Check if app.py and modules exist"""
    print_header("📂 PROJECT FILES")
    
    files_to_check = [
        'app.py',
        'requirements.txt',
        'modules/audio_to_text.py',
        'modules/rl_model.py',
        'modules/emotion_detector.py',
        'modules/explainer.py',
        'templates/index.html'
    ]
    
    for file in files_to_check:
        if Path(file).exists():
            print(f"✅ {file}")
        else:
            print(f"❌ {file} - MISSING!")

def test_audio_import():
    """Test if audio_to_text module can be imported"""
    print_header("🎧 AUDIO_TO_TEXT MODULE")
    
    try:
        from modules.audio_to_text import convert_audio_to_text, convert_to_wav
        print("✅ Module imports successfully")
        print(f"   convert_audio_to_text: {convert_audio_to_text}")
        print(f"   convert_to_wav: {convert_to_wav}")
    except Exception as e:
        print(f"❌ Module import failed: {e}")

def test_with_sample_file():
    """Test processing with a sample file"""
    print_header("🧪 TEST WITH SAMPLE FILE")
    
    test_files = [
        'test.wav',
        'sample.mp3',
        'audio.ogg',
        'podcast.mpeg'
    ]
    
    found_file = None
    for file in test_files:
        if Path(file).exists():
            found_file = file
            break
    
    if found_file:
        print(f"Found test file: {found_file}")
        print("To test, run:")
        print(f"  python -c \"from modules.audio_to_text import convert_audio_to_text; result = convert_audio_to_text('{found_file}'); print(result[:100])\"")
    else:
        print("❌ No test audio files found in current directory")
        print("   To test, provide a .wav file in the project root directory")
        print("   Then run the command above")

def main():
    """Run all diagnostics"""
    print("\n" + "="*60)
    print("  🔍 PODCAST SUMMARIZATION SYSTEM - DIAGNOSTICS")
    print("="*60)
    
    check_python_version()
    check_packages()
    check_uploads_folder()
    check_ffmpeg()
    check_ntlk_data()
    check_app_file()
    test_audio_import()
    test_with_sample_file()
    
    print_header("✨ DIAGNOSTICS COMPLETE")
    print("""
If all checks passed:
  1. python app.py
  2. Open http://localhost:5000
  3. Upload an audio file

If any checks failed:
  - Follow the suggestions above
  - Fix the issue
  - Run this script again to verify
""")

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nDiagnostics cancelled")
    except Exception as e:
        print(f"\n\n❌ Error running diagnostics: {e}")
