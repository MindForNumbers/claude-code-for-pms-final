#!/bin/bash
# Rebuilds the 46-second opening film as film.mp4 in this folder (about a minute, Mac only).
# Needs Google Chrome, Python with numpy, Apple's Swift tools, and internet for the font.
# To use the result, copy film.mp4 over ../hype.mp4.
set -e
cd "$(dirname "$0")"
mkdir -p frames
(python3 score.py && afconvert -f m4af -d aac -b 224000 film.wav film.m4a) & sound=$!
swiftc -O -o enc enc.swift & tool=$!
python3 shoot.py 0:8 1:8 2:8 3:8 4:8 5:8 6:8 7:8
wait $sound; wait $tool
[ "$(ls frames | wc -l)" -eq 1380 ] || { echo "Some frames are missing"; exit 1; }
./enc frames film.m4a "$PWD/film.mp4" 30 5000000
