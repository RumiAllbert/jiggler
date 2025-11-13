# 🖱️ Enhanced Mouse Jiggler

> ⚠️ **EDUCATIONAL PURPOSES ONLY** ⚠️
> 
> This project is provided for **educational and research purposes only**. It demonstrates concepts related to automation, input simulation, and Python programming. 
> 
> **Important Disclaimer:**
> - Using automation tools to circumvent workplace monitoring or time-tracking systems may violate your employment agreement or company policies
> - Misuse of this software could result in disciplinary action or termination
> - The authors and contributors are not responsible for any consequences resulting from the use or misuse of this software
> - Use responsibly and only in environments where you have explicit permission
> 
> This tool is intended for learning Python automation, understanding system interactions, and educational demonstrations. Always respect your employer's policies and use technology ethically.

---

A Python script that keeps your computer active by moving the mouse and typing realistic work-related content. Demonstrates automation concepts and input simulation techniques.

## ✨ Features

### **Enhanced Typing (NEW!)**
- **Every other action** alternates between mouse movement and typing
- **Realistic content**: Types full sentences like "Working on the quarterly report analysis"
- **Variable content**: Full sentences, partial sentences, or work-related words
- **Natural timing**: Realistic typing speed with pauses for "thinking"
- **Safe deletion**: All typed content is immediately deleted

### **Smart Mouse Movement**
- Random large movements across the screen
- Small "jiggle" movements from current position
- Smooth, natural movement patterns
- Avoids screen edges and corners

### **Safety Features**
- Emergency stop: Move mouse to top-left corner
- Graceful shutdown: Press `Ctrl+C`
- No permanent typing: All text is immediately deleted
- Realistic timing intervals (20-40 seconds by default)

## 🚀 Quick Start

```bash
# Run with default settings (20-40 second intervals)
./run_jiggler.sh

# Or run directly with Python/uv
uv run python mouse_jiggler.py

# Run with custom timing (e.g., 15-30 seconds)
./run_jiggler.sh --min-interval 15 --max-interval 30

# Or using the Python script directly
python mouse_jiggler.py --min-interval 15 --max-interval 30

# Run in quiet mode (suppress status messages)
python mouse_jiggler.py --quiet

# Show help and all options
python mouse_jiggler.py --help
```

## 📋 What It Does

The script follows this pattern:
1. **Action 1**: Move mouse (jiggle or random movement)
2. **Action 2**: Type realistic work content and delete it
3. **Action 3**: Move mouse again
4. **Action 4**: Type different content and delete it
5. And so on...

### **Sample Typed Content**
- "Working on the quarterly report analysis"
- "Reviewing the project requirements document" 
- "Preparing for the team meeting tomorrow"
- "implementation architecture framework"
- "analysis development optimization"

## 🎛️ Customization

Edit `mouse_jiggler.py` to customize:
- **Timing intervals**: Change `min_interval` and `max_interval`
- **Sentence content**: Add your own sentences to `sample_sentences`
- **Work words**: Modify `random_words` list
- **Typing frequency**: Adjust the alternating pattern in `perform_action()`

## 🛑 Stopping the Script

- **Normal stop**: Press `Ctrl+C` in the terminal
- **Emergency stop**: Move your mouse to the top-left corner of the screen
- The script will show a shutdown message and exit cleanly

## 📊 Example Output

```
🖱️  Mouse Jiggler started!
📺 Screen size: 2560x1440
⏱️  Interval: 20-40 seconds
⌨️  Enhanced typing: sentence-like content every ~2 actions
🛑 Press Ctrl+C to stop
--------------------------------------------------
🖱️  Jiggled mouse by (23, -15)
😴 Sleeping for 32 seconds... (Action #1)

⌨️  Typed and deleted: 'Analyzing the customer feedback data' (35 chars)
😴 Sleeping for 28 seconds... (Action #2)

🖱️  Moved mouse to (1247, 892)
😴 Sleeping for 25 seconds... (Action #3)
```

## 🔧 Technical Details

- **Built with**: Python 3.11+ and pyautogui
- **Dependencies**: Managed with uv
- **Platform**: macOS (tested), Windows, Linux
- **Safety**: FAILSAFE enabled, graceful error handling, platform compatibility checks

## 📝 Requirements

- Python 3.11 or higher
- [uv](https://github.com/astral-sh/uv) package manager (or pip)
- Required permissions for mouse/keyboard control (may require accessibility permissions on macOS)

## 🛠️ Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/jiggler.git
cd jiggler

# Install dependencies using uv
uv sync

# Or using pip
pip install pyautogui
```

## ⚖️ License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request. This is an educational project, so contributions that improve code quality, documentation, or add educational value are especially appreciated.

## ⚠️ Legal & Ethical Notice

This software is provided as-is for educational purposes. Users are responsible for ensuring their use complies with all applicable laws, regulations, and organizational policies. The maintainers assume no liability for misuse of this software.
