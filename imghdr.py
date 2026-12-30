# imghdr.py - Python 3.13 Fix
# Ye file python-telegram-bot 13.15 ke liye hai

import os

def what(filename, h=None):
    if h is None:
        if isinstance(filename, str):
            try:
                with open(filename, 'rb') as f:
                    h = f.read(32)
            except:
                return None
        else:
            try:
                h = filename.read(32)
            except:
                return None
    if not h:
        return None

    # JPEG
    if h[:3] == b'\xff\xd8\xff':
        return 'jpeg'
    # PNG
    if h[:8] == b'\x89PNG\r\n\x1a\n':
        return 'png'
    # GIF
    if h[:6] in (b'GIF87a', b'GIF89a'):
        return 'gif'
    # BMP
    if h[:2] == b'BM':
        return 'bmp'
    # WEBP
    if h[:4] == b'RIFF' and h[8:12] == b'WEBP':
        return 'webp'
    # TIFF
    if h[:2] in (b'MM', b'II'):
        return 'tiff'
    # PPM / PGM / PBM
    if h[:1] == b'P' and h[1:2] in b'123456':
        return 'ppm'
    # XBM
    if h[:7] == b'#define':
        return 'xbm'
    # RASTER
    if h[:4] == b'\x59\xa6\x6a\x95':
        return 'rast'
    # SGI
    if h[:2] == b'\x01\xda':
        return 'rgb'
    return None

# Old wale functions bhi rakh diye taaki koi error na aaye
tests = []

def test_jpeg(h, f):
    if h[:3] == b'\xff\xd8\xff':
        return 'jpeg'

def test_png(h, f):
    if h[:8] == b'\x89PNG\r\n\x1a\n':
        return 'png'

def test_gif(h, f):
    if h[:6] in (b'GIF87a', b'GIF89a'):
        return 'gif'
