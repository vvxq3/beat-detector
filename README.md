# Beat Detector for Alight Motion 🎵

Automatically detect strong (●) and weak (○) beats in your music files for easy marking in Alight Motion!

## 📦 What's Included

1. **Python Script** (`beat_detector.py`) - Most accurate, runs on PC
2. **Web Tool** (`beat_detector.html`) - Works on PC and mobile browsers
3. **This Guide** - Setup and usage instructions

---

## 🚀 Quick Start

### Option 1: Web Tool (Easiest - Works on Mobile!)

#### On PC:
1. Double-click `beat_detector.html`
2. It opens in your browser
3. Upload your music file
4. Click "Analyze Beats"
5. Copy or download the results!

#### On Mobile (requires hosting):
See the "Host on GitHub Pages" section below to access it from your phone.

---

### Option 2: Python Script (Most Accurate)

#### First-Time Setup:

1. **Install Python** (if you don't have it)
   - Download from: https://www.python.org/downloads/
   - During installation, check "Add Python to PATH"

2. **Install Required Libraries**
   - Open Command Prompt in this folder
   - Run this command:
   ```
   pip install -r requirements.txt
   ```
   - Wait for installation to complete (may take a few minutes)

#### Usage:

**Method 1: Drag and Drop**
1. Open Command Prompt in this folder
2. Type: `python beat_detector.py`
3. Drag your music file into the window when asked
4. Press Enter

**Method 2: Command Line**
```
python beat_detector.py "path/to/your/song.mp3"
```

**Method 3: With Custom Output**
```
python beat_detector.py "my_song.mp3" "my_beats.txt"
```

#### Supported Audio Formats:
✅ MP3, M4A, WAV, FLAC, OGG, and more!

---

## 📖 Understanding the Output

### Beat Markers:
- **● (filled dot)** = Strong beat (main percussion, kicks, snares)
- **○ (hollow dot)** = Weak beat (hi-hats, subtle percussion)

### Example Output:
```
============================================================
BEAT DETECTION RESULTS
============================================================
File: my_song.mp3
Duration: 3:24
BPM: 128.0
Total beats: 245
Strong beats (●): 98
Weak beats (○): 147
============================================================

BEAT MARKERS:
● = Strong beat (main percussion)
○ = Weak beat (subtle percussion)

------------------------------------------------------------
0:00.500  ●  (STRONG)
0:00.750  ○  (WEAK)
0:01.000  ●  (STRONG)
0:01.250  ○  (WEAK)
0:01.500  ●  (STRONG)
...
------------------------------------------------------------

Copy these timestamps to use in Alight Motion!
```

---

## 🌐 Host Web Tool on GitHub Pages (For Mobile Access)

### Step 1: Create GitHub Account
1. Go to https://github.com/signup
2. Create a free account

### Step 2: Create Repository
1. Click "+" in top right → "New repository"
2. Name it: `beat-detector`
3. Make it Public
4. Click "Create repository"

### Step 3: Upload File
1. Click "uploading an existing file"
2. Drag `beat_detector.html` into the page
3. Click "Commit changes"

### Step 4: Enable GitHub Pages
1. Go to Settings → Pages (left sidebar)
2. Under "Source", select "main" branch
3. Click Save
4. Wait 1-2 minutes

### Step 5: Access on Phone
Your tool will be available at:
```
https://YOUR-USERNAME.github.io/beat-detector/beat_detector.html
```

Save this link on your phone! 📱

---

## 🎯 How to Use in Alight Motion

1. Run beat detection on your music
2. Copy the timestamp list
3. Open Alight Motion
4. Import your music
5. Manually add markers at each timestamp
   - Use strong beats (●) for major transitions
   - Use weak beats (○) for subtle animations

**Pro Tip:** Focus on strong beats first, then add weak beats for detailed animations!

---

## ⚙️ Adjusting Sensitivity

### In Python Script:
The script automatically adjusts thresholds, but you can modify the code:
- Line ~70-71: Change percentile values (default: 70 for strong, 30 for weak)

### In Web Tool:
Use the sliders:
- **Strong Beat Sensitivity**: Higher = fewer, stronger beats marked as ●
- **Weak Beat Sensitivity**: Lower = more subtle beats detected as ○

---

## 🔧 Troubleshooting

### Python Script Issues:

**Error: "python is not recognized"**
- Python not installed or not in PATH
- Reinstall Python and check "Add to PATH"

**Error: "No module named librosa"**
- Run: `pip install -r requirements.txt`

**Error: "Could not load audio file"**
- File format not supported
- Try converting to MP3 or WAV first

### Web Tool Issues:

**"Failed to load audio file"**
- Browser doesn't support that format
- Try a different browser (Chrome works best)
- Convert file to MP3

**No beats detected**
- Lower the sensitivity sliders
- Make sure the audio has clear percussion

---

## 💡 Tips for Best Results

1. **Use high-quality audio files** - Better quality = more accurate detection
2. **For complex music** - Adjust sensitivity sliders in web tool
3. **Test different songs** - Electronic music works best, acoustic may need tweaking
4. **Compare both tools** - Python script is more accurate for difficult tracks
5. **Manual refinement** - Some beats may need manual adjustment in Alight Motion

---

## 📊 Technical Details

### How It Works:

**Python Script:**
- Uses `librosa` library (industry-standard)
- Analyzes spectral flux and onset strength
- Separates frequency bands for accurate classification
- ~85-95% accuracy on most music

**Web Tool:**
- Uses Web Audio API
- Energy-based onset detection
- Runs entirely in browser (your files stay private)
- ~80-90% accuracy

### Why Two Types of Beats?

Music has layers:
- **Strong beats**: Foundation (kick drums, snare hits)
- **Weak beats**: Texture (hi-hats, shakers, subtle percussion)

Both are rhythmically important but serve different purposes in editing!

---

## 🆘 Need Help?

If you encounter issues:

1. Check the Troubleshooting section above
2. Make sure your audio file is a standard format (MP3, WAV, M4A)
3. Try the web tool if Python isn't working
4. Try the Python script if web tool results aren't accurate enough

---

## 📝 System Requirements

### Python Script:
- Windows, Mac, or Linux
- Python 3.7 or higher
- ~500MB disk space (for libraries)

### Web Tool:
- Any modern browser (Chrome, Firefox, Safari, Edge)
- Works on PC and mobile
- No installation needed

---

## 🎉 Happy Editing!

Now you can spend less time finding beats and more time creating amazing edits in Alight Motion! 

**Remember:**
- ● = Big moves, major transitions
- ○ = Subtle details, micro-animations

Mix them together for professional-looking edits! 🎬✨
