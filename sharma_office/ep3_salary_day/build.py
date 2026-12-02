#!/usr/bin/env python3
"""Assemble Sharma Ep 3 - Salary Day (35s, 1080x1920) from ElevenLabs assets."""
import os, subprocess

ROOT = os.path.dirname(os.path.abspath(__file__))
A = os.path.join(ROOT, "assets")
W = os.path.join(ROOT, "work")
os.makedirs(W, exist_ok=True)
FONT = "/usr/share/fonts/opentype/inter/Inter-Black.otf"
FONT2 = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
FPS = 30


def run(cmd):
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)


_n = [0]


def tf(text):
    _n[0] += 1
    p = os.path.join(W, f"t{_n[0]}.txt")
    with open(p, "w") as f:
        f.write(text)
    return p


def dt(text, y, size=72, color="white", start=None, end=None, box=None,
       font=FONT, x="(w-text_w)/2", border=7):
    s = (f"drawtext=fontfile={font}:textfile={tf(text)}:expansion=none:"
         f"fontsize={size}:fontcolor={color}:x={x}:y={y}:"
         f"borderw={border}:bordercolor=black@0.9")
    if box:
        s += f":box=1:boxcolor={box}:boxborderw=24"
    if start is not None:
        s += f":enable='between(t,{start},{end})'"
    return s


def segment(name, img, dur, texts, zoom=0.0006, shake_times=()):
    """Still image -> slow zoom (Ken Burns) + optional shakes + text overlays."""
    frames = int(dur * FPS)
    vf = [
        "scale=2160:3840",
        f"zoompan=z='1+{zoom}*on':d=1:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s=1080x1920:fps={FPS}",
    ]
    if shake_times:
        cond = "+".join(f"between(t,{t},{t+0.25})" for t in shake_times)
        vf.append("pad=1120:1960:20:20:color=black")
        vf.append(f"crop=1080:1920:x='20+({cond})*14*sin(t*90)':y='20+({cond})*10*cos(t*110)'")
    vf += texts
    vf.append("format=yuv420p")
    out = os.path.join(W, f"{name}.mp4")
    run(["ffmpeg", "-y", "-loop", "1", "-i", img, "-vf", ",".join(vf),
         "-frames:v", str(frames), "-r", str(FPS), "-c:v", "libx264",
         "-preset", "medium", "-crf", "18", out])
    return out


img = lambda n: os.path.join(A, n)
TOP, BOT = 200, 1560
segs = []

# S1 0-4  Hook
segs.append(segment("s1", img("s1.png"), 4, [
    dt("₹45,000 CREDITED", TOP, 92, "#FFD23F", 0.3, 4, box="black@0.55"),
    dt("Salary day =", BOT, 70, start=1.6, end=4),
    dt("1 din ka RAJA", BOT + 95, 92, "#FFD23F", 1.6, 4),
], zoom=0.0012))

# S2 4-8  Dream
segs.append(segment("s2", img("s2.png"), 4, [
    dt("Iss baar toh...", TOP - 40, 72),
    dt("iPhone PAKKA!", TOP + 50, 96, "#FFD23F"),
]))

# S3 8-20  Deductions (6 x 2s)
deds = [("Home Loan EMI", "12,000", "33,000"), ("Rent", "15,000", "18,000"),
        ("Bijli Bill", "3,200", "14,800"), ("Credit Card", "9,800", "5,000"),
        ("Mummy ki dawai", "2,000", "3,000"), ("Biwi: Diwali shopping?", "2,500", "500")]
t3 = [dt("₹45,000", 905, 30, "#1b1b1b", 0, 0.3, font=FONT2, x="417-text_w/2", border=0)]
for i, (what, amt, bal) in enumerate(deds):
    a, b = 0.3 + i * 2, 0.3 + i * 2 + 2 if i < 5 else 12
    t3 += [
        dt(f"- ₹{amt}", TOP - 20, 110, "#FF4D4D", a, b, box="black@0.6"),
        dt(what, TOP + 130, 64, "white", a, b),
        dt("Balance", 870, 22, "#555555", a, b, font=FONT2, x="417-text_w/2", border=0),
        dt(f"₹{bal}", 905, 30 if len(bal) > 3 else 44,
           "#D62828" if i == 5 else "#1b1b1b", a, b, font=FONT2, x="417-text_w/2", border=0),
    ]
t3.append(dt("ARRE... ARRE... ARRE!", BOT + 60, 74, "#FFD23F", 6.5, 12))
segs.append(segment("s3", img("s3.png"), 12, t3, zoom=0.0,
                    shake_times=[0.3 + i * 2 for i in range(6)]))

# S4 20-23  False relief
segs.append(segment("s4", img("s3.png"), 3, [
    dt("Chalo... ₹500 toh bache", TOP, 70),
    dt("Aaj SAMOSA PARTY!", BOT + 60, 84, "#FFD23F", 0.8, 3),
], zoom=0.0010))

# S5 23-29  Boss strikes
segs.append(segment("s5", img("s5.png"), 6, [
    dt("BOSS KI B'DAY PARTY", TOP - 20, 80, "#FFD23F", box="black@0.55"),
    dt("Contribution: sirf ₹500", BOT + 40, 72, start=1.2, end=6),
]))

# S6 29-35  Deadpan ending
segs.append(segment("s6", img("s6.png"), 6, [
    dt("Salary aayi thi...", TOP - 30, 72, start=0.3, end=6),
    dt("bas MILI NAHI.", TOP + 60, 84, "#FFD23F", 1.4, 6),
    dt("MAHINA SHURU,", 1180, 100, "#FFFFFF", 3.0, 6, box="#C1121F@0.92", border=0),
    dt("PAISA KHATAM", 1320, 100, "#FFFFFF", 3.0, 6, box="#C1121F@0.92", border=0),
    dt("Next salary in: 29 days", BOT, 60, "white", 4.0, 6),
    dt("Tag that friend!", BOT + 90, 66, "#FFD23F", 4.0, 6),
], zoom=0.0008))

# concat video
lst = os.path.join(W, "list.txt")
with open(lst, "w") as f:
    f.writelines(f"file '{s}'\n" for s in segs)
video = os.path.join(W, "video.mp4")
run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", video])

# --- synthetic SFX (free) ---
def synth(name, expr, dur):
    p = os.path.join(W, name)
    run(["ffmpeg", "-y", "-f", "lavfi", "-i",
         f"aevalsrc='{expr}':s=44100:d={dur}", "-ac", "2", p])
    return p

buzz = synth("buzz.wav", "0.5*sin(2*PI*170*t)*gt(sin(2*PI*28*t),0)*lt(mod(t,0.45),0.3)", 0.9)
ding = synth("ding.wav", "0.45*(sin(2*PI*1318*t)+0.6*sin(2*PI*1975*t))*exp(-7*t)", 0.6)
dun = synth("dun.wav",
            "0.5*(between(t,0,0.28)*sin(2*PI*110*t)+between(t,0.35,0.63)*sin(2*PI*104*t)"
            "+gte(t,0.72)*sin(2*PI*82*t)*exp(-1.2*(t-0.72)))"
            "*(1+0.5*sin(2*PI*3*110*t))/1.5", 2.2)

# --- audio mix: (file, start_sec, volume) ---
cues = [
    (buzz, 0.05, 0.9), (img("vo1.mp3"), 0.6, 1.0),
    (img("vo2.mp3"), 14.6, 1.0),
    (dun, 23.0, 0.9), (img("vo3.mp3"), 24.0, 1.0),
    (img("vo4.mp3"), 29.3, 1.0),
    (img("stamp.mp3"), 32.0, 1.0), (img("trombone.mp3"), 32.4, 0.8),
] + [(ding, 8.3 + i * 2, 0.7) for i in range(6)]

inputs, filt, labels = [], [], []
# music: loop, play 4s -> 20s (hard cut), duck under VO2
inputs += ["-stream_loop", "-1", "-i", img("music.mp3")]
filt.append("[0:a]atrim=0:16,asetpts=PTS-STARTPTS,"
            "volume='if(between(t,10.4,12.6),0.12,0.32)':eval=frame,"
            "afade=t=out:st=15.85:d=0.15,adelay=4000|4000[m]")
labels.append("[m]")
for i, (f, st, vol) in enumerate(cues, start=1):
    inputs += ["-i", f]
    ms = int(st * 1000)
    filt.append(f"[{i}:a]aformat=sample_rates=44100:channel_layouts=stereo,"
                f"volume={vol},adelay={ms}|{ms}[a{i}]")
    labels.append(f"[a{i}]")
filt.append("".join(labels) + f"amix=inputs={len(labels)}:normalize=0,"
            "alimiter=limit=0.95,atrim=0:35[out]")
audio = os.path.join(W, "mix.m4a")
run(["ffmpeg", "-y", *inputs, "-filter_complex", ";".join(filt),
     "-map", "[out]", "-c:a", "aac", "-b:a", "192k", audio])

final = os.path.join(ROOT, "Sharma_Ep3_Salary_Day.mp4")
run(["ffmpeg", "-y", "-i", video, "-i", audio, "-map", "0:v", "-map", "1:a",
     "-c:v", "copy", "-c:a", "copy", "-shortest", "-movflags", "+faststart", final])
print(final)
