# Transparent Clock

A customizable transparent desktop clock overlay for Windows with multiple features and digital LED-style fonts.

![Transparent Clock Demo](https://img.shields.io/badge/Python-3.7+-blue.svg)
![Platform](https://img.shields.io/badge/Platform-Windows-lightgrey.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

## Features

### 🎨 **Visual Customization**
- **5 Color Schemes**: Green, Red, Blue, Yellow, Magenta
- **5 Font Options**: Arial, Courier New, Times New Roman, DS-Digital (LED), Consolas
- **10 Font Sizes**: 40px to 160px
- **70% Transparency**: Semi-transparent overlay

### 🎵 **Audio Features**
- **Hourly Chime**: 3-beep chime every hour
- **Toggle Chime**: Enable/disable with visual feedback

### 🖱️ **Interactive Controls**
- **Drag to Move**: Left-click and drag anywhere
- **Font Size**: Single left-click to cycle sizes
- **Font Type**: Right-click to change fonts
- **Color Scheme**: Shift+Left Click to cycle colors
- **Chime Toggle**: Ctrl+Left Click to enable/disable
- **Maximize**: Double-click to toggle fullscreen
- **Minimize**: Ctrl+M or Alt+M to hide/restore

### ⌨️ **Keyboard Shortcuts**
- `ESC` or `Alt+F4` - Exit application
- `Ctrl+M` or `Alt+M` - Minimize/restore
- `Shift+Left Click` - Change color scheme
- `Ctrl+Left Click` - Toggle hourly chime

## Installation

### Prerequisites
- Python 3.7 or higher
- Windows OS
- tkinter (usually included with Python)

### Quick Start
1. **Clone the repository**:
   ```bash
   git clone https://github.com/yourusername/transparent-clock.git
   cd transparent-clock
   ```

2. **Run the application**:
   ```bash
   python tclockv1.py
   ```

3. **Or use the batch file**:
   ```bash
   TransparentClock.bat
   ```

### DS-Digital Font Installation (Optional)
For authentic LED-style digits:

1. **Right-click** on `DS-DIGI.TTF` → **"Install"**
2. **Restart** the clock application
3. **Right-click 3 times** to access DS-Digital font
4. Enjoy authentic 7-segment LED display!

## Usage

### Basic Controls
- **Move**: Left-click and drag the clock anywhere on screen
- **Resize**: Single left-click to cycle through 10 font sizes
- **Style**: Right-click to change between 5 different fonts

### Advanced Features
- **Colors**: Hold Shift and left-click to cycle through color schemes
- **Sound**: Hold Ctrl and left-click to toggle hourly chimes
- **Fullscreen**: Double-click to maximize/restore
- **Hide**: Press Ctrl+M to minimize (creates restore indicator)

### Font Options
1. **Arial** - Clean sans-serif
2. **Courier New** - Typewriter monospace
3. **Times New Roman** - Classic serif
4. **DS-Digital** - LED-style display (if installed)
5. **Consolas** - Modern monospace

### Color Schemes
1. **Green on Black** (default)
2. **Red on Black**
3. **Blue on Black**
4. **Yellow on Black**
5. **Magenta on Black**

## File Structure
```
transparent-clock/
├── tclockv1.py                 # Main application
├── TransparentClock.bat        # Windows batch launcher
├── DS-DIGI.TTF                 # LED font (regular)
├── DS-DIGIB.TTF               # LED font (bold)
├── DS-DIGII.TTF               # LED font (italic)
├── DS-DIGIT.TTF               # LED font (thin)
├── FONT_INSTALLATION_GUIDE.md # Font setup guide
└── README.md                  # This file
```

## Technical Details

### Requirements
- **Python**: 3.7+
- **Libraries**: tkinter, datetime, winsound, threading
- **Platform**: Windows (uses winsound for chimes)

### Features Implementation
- **Transparency**: Uses tkinter's `-alpha` attribute
- **Always on Top**: `-topmost` attribute
- **Borderless**: `overrideredirect(True)`
- **Threading**: Non-blocking chime sounds
- **Auto-centering**: Smart window positioning

## Troubleshooting

### Common Issues
1. **Font not showing LED style**: Install DS-DIGI.TTF font
2. **No sound**: Check Windows sound settings
3. **Clock not visible**: Try different color schemes
4. **Can't move clock**: Ensure you're clicking on the text

### Performance
- **Low CPU usage**: Updates only once per second
- **Memory efficient**: Minimal resource footprint
- **No network required**: Completely offline

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- **DS-Digital Font** by Dusit Supasawat
- **Python tkinter** for GUI framework
- **Windows API** for system integration

## Version History

- **v1.0** - Initial release with basic clock functionality
- **v1.1** - Added color schemes and font options
- **v1.2** - Added hourly chimes and minimize feature
- **v1.3** - Improved maximize/restore and centering

---

**Made with ❤️ for desktop productivity**