#!/bin/bash
# Turns one plain recording into the three commentary voices.
# Use: tools/make-voice.sh recording.m4a bowled-2      then add 'bowled-2' to VOICE in index.html
set -e
in="$1"; out="$(dirname "$0")/../voice/$2"; t=$(mktemp -d); q="ffmpeg -loglevel error -y"
# trim silence at both ends and even out the level
$q -i "$in" -af "highpass=f=80,silenceremove=start_periods=1:start_threshold=-34dB:start_silence=0.02,areverse,silenceremove=start_periods=1:start_threshold=-38dB:start_silence=0.08,areverse,afade=t=in:d=0.012,loudnorm=I=-16:TP=-2:LRA=7" -ar 44100 -ac 1 "$t/a.wav"
end="loudnorm=I=-13:TP=-1:LRA=5,aresample=44100"
# veteran: an old, deep voice on a crackly valve radio
$q -i "$t/a.wav" -af "rubberband=pitch=0.76:tempo=0.88:formant=shifted,apad=pad_dur=0.25" -ar 44100 "$t/v.wav"
$q -i "$t/v.wav" -f lavfi -i "anoisesrc=r=44100:a=0.05:c=pink:s=3" -f lavfi -i "aevalsrc='if(lt(random(1)\,0.0006)\,(random(2)-0.5)*1.6\,0)':s=44100" \
 -filter_complex "[0]bass=g=6:f=180,highpass=f=260,highpass=f=260,lowpass=f=2700,lowpass=f=2700,equalizer=f=900:t=q:w=1:g=7,volume=2.4,asoftclip=type=tanh[v];[2]highpass=f=900,lowpass=f=5000,volume=0.9[c];[1]highpass=f=700,lowpass=f=4500,volume=0.55[n];[v][c][n]amix=inputs=3:duration=first:normalize=0,$end" -b:a 80k -map_metadata -1 "$out-veteran.mp3"
# excitable: high, fast and shouting into the microphone, bouncing around the ground
$q -i "$t/a.wav" -af "rubberband=pitch=1.33:tempo=1.16:formant=shifted,highpass=f=220,treble=g=8:f=3200,acompressor=threshold=-26dB:ratio=9:attack=2:release=60:makeup=6,volume=2,asoftclip=type=atan,apad=pad_dur=0.5,aecho=0.9:0.75:95|190|330:0.36|0.22|0.12,$end" -b:a 80k -map_metadata -1 "$out-excitable.mp3"
# commentary: the plain voice, close up and polished, with a crowd humming behind
$q -i "$t/a.wav" -f lavfi -i "anoisesrc=r=44100:a=0.5:c=brown:s=9" \
 -filter_complex "[0]apad=pad_dur=0.35,highpass=f=110,bass=g=4:f=160,equalizer=f=3000:t=q:w=1:g=5,acompressor=threshold=-24dB:ratio=5:attack=4:release=120:makeup=4,lowpass=f=8000[v];[1]highpass=f=260,lowpass=f=1300,tremolo=f=1.7:d=0.45,tremolo=f=5.3:d=0.3,volume=1.5,afade=t=in:d=0.12[m];[v][m]amix=inputs=2:duration=first:normalize=0,$end" -b:a 80k -map_metadata -1 "$out-commentary.mp3"
rm -r "$t"; ls -l "$out"-*.mp3
