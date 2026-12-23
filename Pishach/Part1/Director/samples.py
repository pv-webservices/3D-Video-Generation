"""Sample the actual delivered picture at six story beats."""
import sys
from finish import BASE, ff

if __name__ == '__main__':
    if 'review' in sys.argv:
        times = [1.15, 3.6, 6.95, 9.4, 13.35, 19.9, 23, 26.8, 28.75, 32.6, 38.15, 41.7,
                 44.4, 47.95, 52.15, 55.1, 58.98, 59.9, 63.7, 69.5, 73.1, 75.9, 81.7,
                 87.15, 90.5, 93.4, 97.3, 99.65, 100.39, 100.91]
        pick = '+'.join(f'eq(n\\,{round(t*24)})' for t in times)
        ff('-threads','2','-i','work/clean0.mp4','-vf',
           f'select={pick},scale=540:960:flags=lanczos,tile=3x2:padding=4:color=0x14121d',
           '-fps_mode','vfr','-q:v','2','work/checked%d.jpg')
        sys.exit(0)
    times = [6.93, 28.41, 38.15, 55.84, 63.7, 90.46]
    pick = '+'.join(f'eq(n\\,{round(t*24)})' for t in times)
    ff('-threads','2','-i',BASE+'-Clean.mp4','-vf',
       f'select={pick},scale=342:608:flags=lanczos,tile=3x2:padding=4:color=0x14121d',
       '-frames:v','1','-q:v','2','work/Performances.jpg')
