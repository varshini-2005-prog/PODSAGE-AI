"""
🔧 ADVANCED TROUBLESHOOTING SCRIPT
Tests each component independently
"""

import os
import sys
from pathlib import Path

print("""
╔════════════════════════════════════════════════════════════╗
║  PODCAST SUMMARIZATION - ADVANCED TROUBLESHOOTING         ║
╚════════════════════════════════════════════════════════════╝
""")

# Test 1: Check project structure
print("\n[1] Checking project structure...")
required_files = [
    'app.py',
    'requirements.txt',
    'modules/audio_to_text.py',
    'modules/rl_model.py',
    'modules/emotion_detector.py',
    'modules/explainer.py',
    'modules/__init__.py',
    'templates/index.html',
]

all_exist = True
for file in required_files:
    exists = Path(file).exists()
    status = "✅" if exists else "❌"
    print(f"  {status} {file}")
    if not exists:
        all_exist = False

if not all_exist:
    print("\n❌ Some files are missing! Cannot proceed.")
    sys.exit(1)

# Test 2: Check imports one by one
print("\n[2] Checking Python imports...")

imports_to_test = [
    ("flask", "Flask web framework"),
    ("speech_recognition", "Speech recognition"),
    ("pydub", "Audio conversion"),
    ("nltk", "Natural language processing"),
    ("textblob", "Sentiment analysis"),
    ("numpy", "Numerical computing"),
]

for module_name, description in imports_to_test:
    try:
        __import__(module_name)
        print(f"  ✅ {module_name:20} ({description})")
    except ImportError as e:
        print(f"  ❌ {module_name:20} - {str(e)}")
        print(f"     Run: pip install {module_name}")

# Test 3: Test audio_to_text module directly
print("\n[3] Testing audio_to_text module...")

try:
    from modules.audio_to_text import convert_to_wav, convert_audio_to_text
    print("  ✅ Functions imported successfully")
    
    # Test with non-existent file to check error handling
    result = convert_audio_to_text("nonexistent_file.wav")
    
    if "Error" in result:
        print(f"  ✅ Error handling works: {result[:50]}...")
    else:
        print(f"  ⚠️  Unexpected result: {result[:50]}...")
        
except Exception as e:
    print(f"  ❌ Error testing module: {e}")
    import traceback
    traceback.print_exc()

# Test 4: Check uploads folder
print("\n[4] Checking uploads folder...")

uploads_path = Path('uploads')
if uploads_path.exists():
    print(f"  ✅ Folder exists: {uploads_path.absolute()}")
else:
    print(f"  ❌ Folder missing: {uploads_path.absolute()}")
    print("  Creating folder...")
    uploads_path.mkdir(exist_ok=True)
    print("  ✅ Folder created")

# Test if writable
test_file = uploads_path / "_test_write.txt"
try:
    test_file.write_text("test")
    test_file.unlink()
    print("  ✅ Folder is writable")
except Exception as e:
    print(f"  ❌ Folder is NOT writable: {e}")

# Test 5: Check Flask app directly
print("\n[5] Testing Flask app...")

try:
    from flask import Flask as FlaskCheck
    print("  ✅ Flask imported")
    
    # Try to create a minimal app
    test_app = FlaskCheck(__name__)
    print("  ✅ Flask app object created")
    
    # Now try to import our actual app
    try:
        import app as actual_app
        print("  ✅ app.py imported successfully")
        print(f"  ✅ Flask app object: {actual_app.app}")
    except Exception as e:
        print(f"  ❌ Error importing app.py: {e}")
        import traceback
        traceback.print_exc()
        
except Exception as e:
    print(f"  ❌ Flask test failed: {e}")

# Test 6: ffmpeg check
print("\n[6] Checking FFmpeg...")

try:
    import subprocess
    result = subprocess.run(['ffmpeg', '-version'], 
                          capture_output=True, text=True, timeout=3)
    if result.returncode == 0:
        print("  ✅ FFmpeg is installed")
        lines = result.stdout.split('\n')
        if lines:
            print(f"  ℹ️  {lines[0][:50]}")
    else:
        print("  ⚠️  FFmpeg found but returned error code")
except FileNotFoundError:
    print("  ⚠️  FFmpeg NOT found in PATH")
    print("     (Required only for .mp3/.ogg conversion)")
except Exception as e:
    print(f"  ⚠️  Could not check FFmpeg: {e}")

# Test 7: Port availability
print("\n[7] Checking port 5000...")

try:
    import socket
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    result = sock.connect_ex(('localhost', 5000))
    sock.close()
    if result != 0:
        print("  ✅ Port 5000 is available")
    else:
        print("  ⚠️  Port 5000 is already in use")
        print("     (Flask will fail to start)")
except Exception as e:
    print(f"  ⚠️  Could not check port: {e}")

# Summary
print("\n" + "="*60)
print("✨ DIAGNOSTICS COMPLETE")
print("="*60)

print("""
NEXT STEPS:
1. Review the results above
2. Fix any ❌ marked items
3. Run: python app.py
4. Visit: http://localhost:5000

For specific errors:
- ❌ Missing imports: pip install <package>
- ❌ Port in use: Change port in app.py to 5001
- ❌ FFmpeg error: Install from https://ffmpeg.org/download.html
""")
