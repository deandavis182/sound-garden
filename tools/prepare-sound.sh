#!/bin/sh
# Turn a raw candidate recording into a Sound Garden letter sound.
#
#   tools/prepare-sound.sh raw/sh-take3.wav sh      -> writes out/sh.mp3
#
# What it does (see research/ai-sounds.md, "File format"):
#   mono, 44.1 kHz, trims silence at both ends (anything quieter than -45 dB),
#   5 ms fade in and 20 ms fade out so there is no click, peak-normalises to -2 dBFS
#   (the same peak level as the current sounds), and saves a 96 kbps constant
#   bitrate mp3, the same format as the files in sounds/.
# Needs ffmpeg (https://ffmpeg.org). It never touches sounds/; copy files in yourself
# (or let the daily run do it) once you have compared them on tools/sound-review.html.
set -eu
if [ $# -ne 2 ]; then echo "usage: $0 input-file sound-name   (e.g. $0 take.wav sh)" >&2; exit 1; fi
in=$1; name=$2
case $name in *[!a-z]*|'') echo "sound name must be lower-case letters, like sh or a" >&2; exit 1;; esac
outdir=${OUT:-out}; mkdir -p "$outdir"
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
trim="silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.005,areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.005,areverse"
fade="afade=t=in:d=0.005,areverse,afade=t=in:d=0.02,areverse"
ffmpeg -nostdin -hide_banner -loglevel error -y -i "$in" -ac 1 -ar 44100 -af "$trim,$fade" -c:a pcm_s16le "$tmp/t.wav"
peak=$(ffmpeg -nostdin -hide_banner -i "$tmp/t.wav" -af volumedetect -f null - 2>&1 | sed -n 's/.*max_volume: \(-*[0-9.]*\) dB.*/\1/p')
[ -n "$peak" ] || { echo "could not measure $in (is it silent?)" >&2; exit 1; }
gain=$(awk -v p="$peak" 'BEGIN{printf "%.2f", -2 - p}')
ffmpeg -nostdin -hide_banner -loglevel error -y -i "$tmp/t.wav" -af "volume=${gain}dB" -c:a libmp3lame -b:a 96k -ar 44100 -ac 1 "$outdir/$name.mp3"
len=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$outdir/$name.mp3")
echo "$outdir/$name.mp3  length ${len}s  gain ${gain} dB"
