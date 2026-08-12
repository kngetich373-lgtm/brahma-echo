#!/bin/bash
set -e

echo "Installing Brahma Echo Linux dependencies..."

# Install system dependencies
if command -v apt-get &> /dev/null; then
    echo "Detected Debian/Ubuntu-based system"
    sudo apt-get update
    sudo apt-get install -y \
        python3-pip python3-venv \
        libportaudio2 libasound2 \
        ffmpeg mpv \
        brightnessctl \
        notify-osd \
        dbus-x11 \
        xdg-utils \
        wmctrl xdotool \
        gnome-control-center \
        scrot \
        espeak-ng
elif command -v pacman &> /dev/null; then
    echo "Detected Arch-based system"
    sudo pacman -S --noconfirm \
        python-pip \
        portaudio alsa-utils \
        ffmpeg mpv \
        brightnessctl \
        libnotify \
        dbus \
        xdg-utils \
        wmctrl xdotool \
        gnome-control-center \
        scrot \
        espeak-ng
elif command -v dnf &> /dev/null; then
    echo "Detected Fedora-based system"
    sudo dnf install -y \
        python3-pip \
        portaudio-devel alsa-utils \
        ffmpeg mpv \
        brightnessctl \
        libnotify \
        dbus-x11 \
        xdg-utils \
        wmctrl xdotool \
        gnome-control-center \
        scrot \
        espeak-ng
else
    echo "Unknown distro. Please install dependencies manually."
    exit 1
fi

# Create virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Upgrade pip
pip install --upgrade pip

# Install Python dependencies
pip install -r requirements-linux.txt

# Install Playwright browsers
playwright install

# Create desktop entry
mkdir -p ~/.local/share/applications
mkdir -p ~/.config/autostart

echo ""
echo "Setup complete!"
echo "Activate the virtual environment with: source .venv/bin/activate"
echo "Run Brahma Echo with: python main.py"
