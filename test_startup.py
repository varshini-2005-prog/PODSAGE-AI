"""
🧪 SIMPLE STARTUP TEST
Run this to find out where the error is happening
"""

import sys
import traceback

test_num = 0

def test(description):
    global test_num
    test_num += 1
    print(f"\n[Test {test_num}] {description}")
    
try:
    test("Import sys and basic modules")
    print("   ✅ OK")
    
    test("Import os and pathlib")
    import os
    from pathlib import Path
    print("   ✅ OK")
    
    test("Import Flask")
    import flask
    from flask import Flask
    print("   ✅ OK - Flask version:", flask.__version__)
    
    test("Import speech_recognition")
    import speech_recognition as sr
    print("   ✅ OK - Version:", sr.__version__)
    
    test("Import pydub")
    from pydub import AudioSegment
    print("   ✅ OK")
    
    test("Import nltk")
    import nltk
    print("   ✅ OK")
    
    test("Import textblob")
    from textblob import TextBlob
    print("   ✅ OK")
    
    test("Import numpy")
    import numpy as np
    print("   ✅ OK - Version:", np.__version__)
    
    test("Import custom modules - audio_to_text")
    from modules.audio_to_text import convert_audio_to_text, convert_to_wav
    print("   ✅ OK")
    
    test("Import custom modules - rl_model")
    from modules.rl_model import rl_summarize
    print("   ✅ OK")
    
    test("Import custom modules - emotion_detector")
    from modules.emotion_detector import detect_emotion
    print("   ✅ OK")
    
    test("Import custom modules - explainer")
    from modules.explainer import explain_summary
    print("   ✅ OK")
    
    test("Import app.py (just imports, not running)")
    import app as app_module
    print("   ✅ OK - Flask app created")
    
    print("\n" + "="*60)
    print("✨ ALL TESTS PASSED!")
    print("="*60)
    print("\nYour environment is set up correctly.")
    print("Try running: python app.py")
    
except Exception as e:
    print(f"   ❌ FAILED!")
    print(f"\n⚠️  ERROR:\n{str(e)}")
    print(f"\n📋 TRACEBACK:")
    traceback.print_exc()
    print("\n" + "="*60)
    print("❌ ONE OF THE IMPORTS FAILED")
    print("="*60)
    print("\nRead the error above to see what's missing.")
    sys.exit(1)
