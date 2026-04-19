# 🎧 Intelligent Podcast Summarization System

A complete Flask-based web application that processes podcast audio files and generates intelligent summaries using Reinforcement Learning, with emotion detection and explainable AI features.

---

## 🚀 FEATURES

### 1. **Audio Input Processing**
- Upload `.wav` audio files (up to 50MB)
- Automatic speech-to-text conversion using Google Speech Recognition
- Module: `modules/audio_to_text.py`

### 2. **Reinforcement Learning Summarization**
- Q-learning agent learns to select important sentences
- Maintains original order of sentences in summary
- Configurable compression ratio
- Module: `modules/rl_model.py`

### 3. **Emotion Detection**
- Polarity analysis (positive/negative/neutral)
- Subjectivity measurement
- Per-sentence emotion breakdown
- Module: `modules/emotion_detector.py`

### 4. **Explainable AI**
- Shows why sentences were selected
- Identifies key terms/keywords
- Transparency in summarization process
- Module: `modules/explainer.py`

### 5. **Web Interface**
- Beautiful, responsive UI
- Drag-and-drop file upload
- Real-time processing feedback
- Results display with statistics

---

## 📁 PROJECT STRUCTURE

```
project1/
│
├── app.py                 # Main Flask application
│
├── modules/
│   ├── audio_to_text.py   # Speech recognition module
│   ├── rl_model.py        # Q-learning based summarization
│   ├── emotion_detector.py # Sentiment analysis
│   └── explainer.py       # Explainable AI module
│
├── templates/
│   └── index.html         # Web UI template
│
├── static/                # Static files (CSS, JS if added)
│
├── uploads/               # Temporary audio file storage
│
└── requirements.txt       # Python dependencies
```

---

## 🛠️ INSTALLATION & SETUP

### Step 1: Create Virtual Environment
```bash
# Navigate to project directory
cd project1

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Download NLTK Data (One-time)
```bash
python -c "
import nltk
nltk.download('punkt')
nltk.download('stopwords')
"
```

### Step 4: Run the Application
```bash
python app.py
```

The application will start at `http://localhost:5000`

---

## 📖 HOW TO USE

1. **Open Web Interface**: Go to `http://localhost:5000`

2. **Upload Audio**:
   - Click upload area or drag-and-drop a `.wav` file
   - File will be selected automatically

3. **Process**:
   - Click "🚀 Process Audio" button
   - System will process in 4 steps:
     - [1/4] Audio → Text conversion
     - [2/4] RL-based summarization
     - [3/4] Emotion detection
     - [4/4] AI explanation generation

4. **View Results**:
   - **📝 Converted Text**: Full transcript from audio
   - **✨ Summary**: RL-generated condensed version
   - **🧠 Emotion**: Overall sentiment analysis
   - **🔍 Explanation**: Why sentences were selected + key terms

---

## 🤖 HOW IT WORKS

### Audio to Text (Step 1)
```
Audio File (.wav)
    ↓
Speech Recognition API
    ↓
Plain Text Transcript
```

### RL-Based Summarization (Step 2)
```
Text Sentences
    ↓
Q-Learning Agent
  • States: Sentence indices
  • Actions: SELECT or SKIP
  • Rewards: Based on importance
  ↓
Selected Important Sentences
    ↓
Summary (40% compression)
```

**Q-Learning Formula:**
```
Q(s,a) = Q(s,a) + α[r + γ*max(Q(s',a')) - Q(s,a)]
```

### Emotion Detection (Step 3)
```
Text
    ↓
TextBlob Sentiment Analysis
  • Polarity: -1 (negative) to +1 (positive)
  • Subjectivity: 0 (objective) to 1 (subjective)
    ↓
POSITIVE 😊 / NEGATIVE 😞 / NEUTRAL 😐
```

### Explainable AI (Step 4)
```
Original Text + Summary + RL Decisions
    ↓
Extract Important Keywords
    ↓
Analyze Why Each Sentence Selected
    ↓
Generate Explanation + Transparency
```

---

## 📊 EXAMPLE WALKTHROUGH

**Input**: Podcast about AI and Machine Learning

**Output**:
```
Original Text: 2000 characters, 15 sentences
Summary: 800 characters, 6 sentences (40% compression)

Emotion: POSITIVE 😊
- Polarity: 0.65 (moderately positive)
- Subjectivity: 0.72 (somewhat subjective)

Key Terms: artificial, intelligence, machine, learning, neural, networks

Why These Sentences Were Selected:
Sentence 1: "Contains 3 key terms and 18 words"
Sentence 5: "Contains 4 key terms and 22 words"
Sentence 9: "Contains 2 key terms and 15 words"
...
```

---

## 🔧 CONFIGURATION

### Compression Ratio
In `app.py`, change the `compression_ratio` parameter:
```python
rl_result = rl_summarize(text, compression_ratio=0.4)  # Default: 40%
```

### RL Training Episodes
In `modules/rl_model.py`:
```python
agent.train(sentences, episodes=15)  # Default: 15 episodes
```

### Learning Parameters
```python
RLAgent(
    learning_rate=0.1,      # How fast agent learns
    discount_factor=0.9,    # Future reward importance
    epsilon=0.3             # Exploration rate
)
```

---

## 📦 DEPENDENCIES EXPLAINED

| Package | Purpose |
|---------|---------|
| Flask | Web framework |
| SpeechRecognition | Audio to text conversion |
| nltk | Natural language processing |
| textblob | Sentiment analysis |
| numpy | Numerical operations (Q-table) |
| pydub | Audio processing |

---

## ⚠️ IMPORTANT NOTES

1. **Audio Format**: Only `.wav` files are supported
2. **File Size**: Maximum 50MB
3. **Internet Required**: Google Speech Recognition API needs internet connection
4. **Audio Quality**: Clear audio produces better text conversion
5. **Language**: English language support (default)

---

## 🐛 TROUBLESHOOTING

### Issue: "Could not connect to Google Speech Recognition"
**Solution**: Check your internet connection. The app uses Google's free API.

### Issue: "Could not understand the audio"
**Solution**: 
- Ensure audio is clear and loud enough
- Background noise should be minimal
- Audio should be in .wav format

### Issue: Port 5000 already in use
**Solution**: Change port in `app.py`:
```python
app.run(debug=True, host='localhost', port=5001)  # Change to 5001
```

### Issue: Import errors
**Solution**: Make sure all dependencies are installed:
```bash
pip install -r requirements.txt
```

---

## 🎓 LEARNING OUTCOMES

This project teaches:
- ✅ Flask web development
- ✅ Speech recognition and audio processing
- ✅ Reinforcement learning (Q-learning)
- ✅ Natural language processing
- ✅ Sentiment analysis
- ✅ Explainable AI concepts
- ✅ Frontend-backend communication
- ✅ File handling and validation

---

## 📝 CODE EXAMPLES

### Using Audio to Text Module
```python
from modules.audio_to_text import convert_audio_to_text

text = convert_audio_to_text('podcast.wav')
print(text)
```

### Using RL Summarization
```python
from modules.rl_model import rl_summarize

result = rl_summarize(text, compression_ratio=0.4)
print(result['summary'])
```

### Using Emotion Detector
```python
from modules.emotion_detector import detect_emotion

emotion = detect_emotion(text)
print(emotion['overall']['emotion'])  # 'POSITIVE 😊'
```

### Using Explainer
```python
from modules.explainer import explain_summary

explanation = explain_summary(text, summary, indices, sentences)
print(explanation['important_keywords'])
```

---

## 🚀 DEPLOYMENT

To deploy on cloud platforms:

1. **Heroku**:
   ```bash
   heroku create your-app-name
   git push heroku main
   ```

2. **AWS**:
   - Use Elastic Beanstalk or EC2
   - Install Python and dependencies
   - Run `python app.py`

3. **Docker**:
   - Create `Dockerfile`
   - Build and run container

---

## 📄 LICENSE

This project is open source and available for educational purposes.

---

## 👨‍💻 AUTHOR

Built with ❤️ for learning Python and AI/ML concepts.

---

## 📞 SUPPORT

For issues or questions:
1. Check the TROUBLESHOOTING section
2. Review the code comments
3. Check module docstrings with `help()` in Python

---

**Happy Summarizing! 🎧✨**
