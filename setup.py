from setuptools import setup
import os

APP = ['main.py']
DATA_FILES = []
OPTIONS = {
    "argv_emulation": True,
    "packages": ["sounddevice", "numpy", "scipy", "speech_recognition"],
    "frameworks": [
        "resources/libs/libportaudio.dylib"
    ],
    "resources": [
        "output.wav",  # if you use this
    ],
    "includes": ["sounddevice"],
}

setup(
    app=APP,
    name='SkyCue',
    data_files=DATA_FILES,
    options={'py2app': OPTIONS},
    setup_requires=['py2app'],
)
