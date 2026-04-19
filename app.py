"""
🌐 INTELLIGENT PODCAST SUMMARIZATION SYSTEM - FLASK APP
Complete pipeline: Audio Upload → Text → RL Summary → Emotion Detection → Explanation
"""

from flask import Flask, render_template, request, jsonify
from werkzeug.utils import secure_filename
import os
import json
from datetime import datetime

# Import our custom modules
from modules.audio_to_text import convert_audio_to_text
from modules.rl_model import rl_summarize
from modules.emotion_detector import detect_emotion
from modules.explainer import explain_summary

# Initialize Flask app
app = Flask(__name__)

# Configuration
UPLOAD_FOLDER = os.path.join(os.path.dirname(__file__), 'uploads')
# Accept multiple audio formats
ALLOWED_EXTENSIONS = {'wav', 'mp3', 'mpeg', 'ogg'}
MAX_FILE_SIZE = 50 * 1024 * 1024  # 50MB

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = MAX_FILE_SIZE

# Create uploads folder if it doesn't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


@app.route('/')
def index():
    """Render main page"""
    return render_template('index.html')


@app.route('/process', methods=['POST'])
def process_audio():
    """
    Complete pipeline: Audio → Text → Summarization → Emotion → Explanation
    """
    
    try:
        # Check if file is present
        if 'audio_file' not in request.files:
            return jsonify({'error': 'No audio file provided'}), 400
        
        file = request.files['audio_file']
        
        # Check if file is selected
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        # Check file extension
        if not allowed_file(file.filename):
            return jsonify({'error': 'Only .wav, .mp3, .mpeg, .ogg files are allowed'}), 400
        
        # Save file
        filename = secure_filename(file.filename)
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S_')
        filename = timestamp + filename
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        
        # Ensure uploads directory exists
        os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
        
        file.save(filepath)
        
        # Verify file was saved successfully
        if not os.path.exists(filepath):
            return jsonify({'error': 'File upload failed. Could not save the audio file.'}), 500
        
        file_size = os.path.getsize(filepath) / (1024 * 1024)  # Size in MB
        
        print(f"\n{'='*60}")
        print(f"📁 Processing: {filename}")
        print(f"📊 File size: {file_size:.2f} MB")
        print(f"📍 Full path: {filepath}")
        print(f"{'='*60}")
        
        # ===== STEP 1: AUDIO TO TEXT =====
        print("\n[1/4] Converting audio to text...")
        text = convert_audio_to_text(filepath)
        
        if text.startswith("Error"):
            return jsonify({'error': text}), 400
        
        print(f"✅ Text extracted ({len(text)} characters)")
        
        # ===== STEP 2: RL-BASED SUMMARIZATION =====
        print("\n[2/4] Generating RL-based summary...")
        rl_result = rl_summarize(text, compression_ratio=0.4)
        summary = rl_result['summary']
        
        print(f"✅ Summary generated ({rl_result['summary_sentences']}/{rl_result['total_sentences']} sentences)")
        
        # ===== STEP 3: EMOTION DETECTION =====
        print("\n[3/4] Detecting emotions...")
        emotion_result = detect_emotion(text)
        overall_emotion = emotion_result['overall']['emotion']
        
        print(f"✅ Emotion detected: {overall_emotion}")
        
        # ===== STEP 4: EXPLAINABLE AI =====
        print("\n[4/4] Generating explanations...")
        explanation = explain_summary(
            text, 
            summary, 
            rl_result['selected_indices'],
            rl_result['original_sentences']
        )
        
        print(f"✅ Explanation generated")
        
        # ===== BUILD RESPONSE =====
        response = {
            'success': True,
            'original_text': text,
            'summary': summary,
            'text_length': len(text),
            'summary_length': len(summary),
            'compression_ratio': f"{explanation['compression_ratio']}%",
            'emotion': {
                'label': overall_emotion,
                'polarity': emotion_result['overall']['polarity'],
                'subjectivity': emotion_result['overall']['subjectivity']
            },
            'explanation': {
                'keywords': explanation['important_keywords'],
                'selected_sentences_count': explanation['summary_sentences'],
                'total_sentences': explanation['total_sentences'],
                'explanation_text': explanation['explanation'],
                'sentence_details': explanation['selected_sentences']
            }
        }
        
        print(f"\n✨ Processing complete!")
        print(f"{'='*60}\n")
        
        # Clean up uploaded file
        os.remove(filepath)
        
        return jsonify(response), 200
    
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return jsonify({'error': f'Processing failed: {str(e)}'}), 500


@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({'status': 'healthy'}), 200


if __name__ == '__main__':
    print("\n" + "="*60)
    print("🚀 Intelligent Podcast Summarization System")
    print("="*60)
    print("📌 Starting Flask app...")
    print("🌐 Visit: http://localhost:5000")
    print("="*60 + "\n")
    
    # Run Flask app in debug mode
    app.run(debug=True, host='localhost', port=5000)
