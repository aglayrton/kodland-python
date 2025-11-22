#!/usr/bin/env python3
"""
Asset generator for Platform Adventure game
Creates simple sprite images using PIL/Pillow
"""

try:
    from PIL import Image, ImageDraw
except ImportError:
    print("Installing Pillow...")
    import subprocess
    subprocess.check_call(['pip', 'install', 'pillow'])
    from PIL import Image, ImageDraw

import os

# Create directories
os.makedirs('images', exist_ok=True)
os.makedirs('sounds', exist_ok=True)


def create_hero_idle():
    """Hero standing still"""
    img = Image.new('RGBA', (32, 48), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    # Body
    draw.rectangle([10, 15, 22, 40], fill=(0, 120, 255))
    # Head
    draw.ellipse([8, 5, 24, 18], fill=(255, 220, 177))
    # Legs
    draw.rectangle([12, 40, 16, 48], fill=(50, 50, 150))
    draw.rectangle([18, 40, 22, 48], fill=(50, 50, 150))
    img.save('images/hero_idle.png')


def create_hero_walk1():
    """Hero walking frame 1"""
    img = Image.new('RGBA', (32, 48), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    # Body
    draw.rectangle([10, 15, 22, 40], fill=(0, 120, 255))
    # Head
    draw.ellipse([8, 5, 24, 18], fill=(255, 220, 177))
    # Legs - left forward
    draw.rectangle([12, 40, 16, 48], fill=(50, 50, 150))
    draw.rectangle([18, 38, 22, 46], fill=(50, 50, 150))
    img.save('images/hero_walk1.png')


def create_hero_walk2():
    """Hero walking frame 2"""
    img = Image.new('RGBA', (32, 48), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    # Body
    draw.rectangle([10, 15, 22, 40], fill=(0, 120, 255))
    # Head
    draw.ellipse([8, 5, 24, 18], fill=(255, 220, 177))
    # Legs - right forward
    draw.rectangle([12, 38, 16, 46], fill=(50, 50, 150))
    draw.rectangle([18, 40, 22, 48], fill=(50, 50, 150))
    img.save('images/hero_walk2.png')


def create_enemy_idle():
    """Enemy standing still"""
    img = Image.new('RGBA', (32, 32), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    # Body
    draw.ellipse([6, 8, 26, 28], fill=(200, 30, 30))
    # Eyes
    draw.ellipse([10, 12, 14, 16], fill=(255, 255, 0))
    draw.ellipse([18, 12, 22, 16], fill=(255, 255, 0))
    # Mouth
    draw.arc([10, 16, 22, 24], 0, 180, fill=(100, 0, 0), width=2)
    img.save('images/enemy_idle.png')


def create_enemy_walk1():
    """Enemy walking frame 1"""
    img = Image.new('RGBA', (32, 32), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    # Body (slightly bouncing)
    draw.ellipse([6, 6, 26, 26], fill=(200, 30, 30))
    # Eyes
    draw.ellipse([10, 10, 14, 14], fill=(255, 255, 0))
    draw.ellipse([18, 10, 22, 14], fill=(255, 255, 0))
    # Legs
    draw.rectangle([10, 26, 13, 30], fill=(150, 20, 20))
    draw.rectangle([19, 28, 22, 32], fill=(150, 20, 20))
    img.save('images/enemy_walk1.png')


def create_enemy_walk2():
    """Enemy walking frame 2"""
    img = Image.new('RGBA', (32, 32), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    # Body (slightly bouncing)
    draw.ellipse([6, 6, 26, 26], fill=(200, 30, 30))
    # Eyes
    draw.ellipse([10, 10, 14, 14], fill=(255, 255, 0))
    draw.ellipse([18, 10, 22, 14], fill=(255, 255, 0))
    # Legs
    draw.rectangle([10, 28, 13, 32], fill=(150, 20, 20))
    draw.rectangle([19, 26, 22, 30], fill=(150, 20, 20))
    img.save('images/enemy_walk2.png')


def create_coin1():
    """Coin frame 1"""
    img = Image.new('RGBA', (20, 20), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    draw.ellipse([2, 2, 18, 18], fill=(255, 215, 0))
    draw.ellipse([5, 5, 15, 15], fill=(255, 230, 100))
    img.save('images/coin1.png')


def create_coin2():
    """Coin frame 2 - slightly rotated look"""
    img = Image.new('RGBA', (20, 20), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    draw.ellipse([4, 2, 16, 18], fill=(255, 215, 0))
    draw.ellipse([6, 5, 14, 15], fill=(255, 230, 100))
    img.save('images/coin2.png')


def create_coin3():
    """Coin frame 3 - edge view"""
    img = Image.new('RGBA', (20, 20), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    draw.rectangle([8, 2, 12, 18], fill=(255, 215, 0))
    draw.rectangle([9, 5, 11, 15], fill=(255, 230, 100))
    img.save('images/coin3.png')


def create_sounds():
    """Create simple sound files using tone generation"""
    print("Sound files need to be created manually or downloaded.")
    print("For now, creating placeholder sound files...")

    # Create empty .wav files that pgzero can use
    import wave
    import struct

    def create_beep(filename, frequency, duration):
        sample_rate = 22050
        num_samples = int(sample_rate * duration)

        with wave.open(f'sounds/{filename}.wav', 'w') as wav_file:
            wav_file.setnchannels(1)
            wav_file.setsampwidth(2)
            wav_file.setframerate(sample_rate)

            for i in range(num_samples):
                value = int(32767.0 * 0.3 * (1 if (i // 100) % 2 == 0 else -1))
                data = struct.pack('<h', value)
                wav_file.writeframes(data)

    create_beep('jump', 600, 0.1)
    create_beep('coin', 800, 0.1)
    create_beep('damage', 200, 0.2)
    create_beep('victory', 1000, 0.3)
    create_beep('click', 440, 0.05)


if __name__ == '__main__':
    print("Creating sprite images...")
    create_hero_idle()
    create_hero_walk1()
    create_hero_walk2()
    create_enemy_idle()
    create_enemy_walk1()
    create_enemy_walk2()
    create_coin1()
    create_coin2()
    create_coin3()
    print("✓ Sprite images created in images/")

    print("\nCreating sound files...")
    create_sounds()
    print("✓ Sound files created in sounds/")

    print("\n✓ All assets created successfully!")
