#!/usr/bin/env python3
"""Local, descriptive media pipeline; NOT an ASRP hierarchy agent invocation.
Run from any directory: python3 scripts/analyze_channel17.py
Dependencies: ffmpeg, ffprobe, Pillow, numpy. No model/network calls.
"""
from pathlib import Path
import csv
import hashlib
import json
import subprocess
from datetime import datetime, timezone
import numpy as np
import PIL
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / 'studies/2026-11-28-channel17'
VIDEO = BASE / 'originals/-1995808606098125509.mp4'

def run(*args):
    return subprocess.check_output(args, text=True)

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def main():
    for folder in ('frames', 'details', 'evidence'):
        (BASE / folder).mkdir(parents=True, exist_ok=True)
    probe = json.loads(run('ffprobe', '-v', 'quiet', '-show_format', '-show_streams', '-of', 'json', str(VIDEO)))
    probe['format']['filename'] = 'originals/' + VIDEO.name
    (BASE / 'evidence/ffprobe.json').write_text(json.dumps(probe, indent=2)+'\n')
    video = next(s for s in probe['streams'] if s['codec_type'] == 'video')
    assert video['avg_frame_rate'] == '30/1' and int(video['nb_frames']) == 405
    # Exact original frame indices, not fps-filter resampling.
    subprocess.run(['ffmpeg', '-y', '-hide_banner', '-loglevel', 'error', '-i', str(VIDEO),
                    '-vf', "select='not(mod(n,15))'", '-fps_mode', 'vfr', '-q:v', '2',
                    str(BASE / 'frames/frame_%03d.jpg')], check=True)
    frames = sorted((BASE/'frames').glob('frame_*.jpg'))
    assert len(frames) == 27
    fields = ['file', 'source_frame_index', 'time_seconds', 'width', 'height', 'gray_mean', 'gray_std', 'laplacian_variance', 'sha256']
    with (BASE/'evidence/frame-index.csv').open('w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fields); writer.writeheader()
        for i, path in enumerate(frames):
            with Image.open(path) as im:
                a = np.asarray(im.convert('L'), dtype=float)
                lap = a[:-2,1:-1]+a[2:,1:-1]+a[1:-1,:-2]+a[1:-1,2:]-4*a[1:-1,1:-1]
                writer.writerow(dict(file='frames/'+path.name, source_frame_index=i*15, time_seconds=i*.5,
                                     width=im.width, height=im.height, gray_mean=round(a.mean(),3),
                                     gray_std=round(a.std(),3), laplacian_variance=round(lap.var(),3), sha256=digest(path)))
    for batch in range(3):
        sheet=Image.new('RGB',(900,1710),'#18242b'); draw=ImageDraw.Draw(sheet)
        for k,path in enumerate(frames[batch*9:(batch+1)*9]):
            with Image.open(path) as source:
                im=source.copy(); im.thumbnail((294,535))
                x,y=k%3*300,k//3*570; sheet.paste(im,(x,y+30))
                draw.text((x+8,y+8),f'{path.stem} | {(batch*9+k)*.5:.1f} s',fill='white')
        sheet.save(BASE/f'contact-sheet-{batch+1}.jpg',quality=90)
    crops = [('frames/frame_011.jpg',(100,1030,370,1230),'frame_011-label.jpg'),
             ('frames/frame_026.jpg',(270,345,495,490),'frame_026-label.jpg'),
             ('originals/5213442487886753113.jpg',(75,950,285,1090),'photo2-label.jpg')]
    transforms=[]
    for source,box,target in crops:
        with Image.open(BASE/source) as im:
            crop=im.crop(box).rotate(180,expand=True); crop=crop.resize((crop.width*3,crop.height*3))
            crop.save(BASE/'details'/target,quality=95)
        transforms.append(dict(source=source,box_xyxy=box,rotation_degrees=180,resize_factor=3,output='details/'+target,ai_enhancement=False))
    (BASE/'evidence/crop-transforms.json').write_text(json.dumps(transforms,indent=2)+'\n')
    originals=[]
    for path in sorted((BASE/'originals').iterdir()):
        record=dict(path='originals/'+path.name,bytes=path.stat().st_size,sha256=digest(path))
        if path.suffix == '.jpg':
            with Image.open(path) as im:
                record.update(width=im.width,height=im.height,exif_present=bool(im.getexif()))
        originals.append(record)
    receipt=dict(schema='local.media-processing.v1',not_a_hierarchy_receipt=True,
                 created_utc=datetime.now(timezone.utc).isoformat(),script_sha256=digest(Path(__file__)),
                 tools={'ffmpeg':run('ffmpeg','-version').splitlines()[0], 'Pillow':PIL.__version__,'numpy':np.__version__},
                 originals=originals,frame_count=len(frames),sampling='original n=0,15,...,390; t=n/30 seconds',
                 limitations=['No biological effect measurement','No independent agent review','Audio preserved, not transcribed'])
    (BASE/'evidence/local-processing.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
    print('OK: 27 frames, 3 sheets, 3 label crops, manifest and descriptive QC')

if __name__ == '__main__':
    main()
