# DS-Digital Font Installation Guide

## Problem
The DS-Digital TTF files are in the folder but tkinter can't use them properly because they're not installed in Windows.

## Solution: Install Fonts Manually

### Step 1: Install DS-Digital Font
1. **Right-click on `DS-DIGI.TTF`** in the file explorer
2. **Select "Install"** or **"Install for all users"**
3. Windows will copy the font to the system fonts folder
4. **Repeat for other TTF files** if desired:
   - `DS-DIGIB.TTF` (Bold)
   - `DS-DIGII.TTF` (Italic)  
   - `DS-DIGIT.TTF` (Thin)

### Step 2: Verify Installation
1. Open **Windows Settings** → **Personalization** → **Fonts**
2. Search for **"DS-Digital"**
3. You should see the font listed

### Step 3: Restart Your Clock App
1. Close the transparent clock if running
2. Run `python tclockv1.py` again
3. **Right-click** to cycle to font #3
4. You should now see **TRUE LED-style digits**!

## Alternative: Use Built-in Digital Fonts

If DS-Digital still doesn't work, the clock uses these digital-style fonts:
1. **Arial** - Clean
2. **Courier New** - Typewriter style
3. **Consolas** - Modern monospace (most digital-looking)
4. **Fixedsys** - Old computer style
5. **Verdana** - Wide

**Fixedsys** and **Consolas** give the most digital appearance without installing custom fonts.

## Test Font Installation
Run: `python font_loader.py` to test which fonts work properly.