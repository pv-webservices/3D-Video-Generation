"""Write PartN/Director/Sound-Timing.csv: every line and sound of the finished picture with its time. Run: py -3.14 Series/soundsheet.py"""
import csv,json,runpy
from pathlib import Path
HERE=Path(__file__).resolve().parent
NAMES=dict(ma='Amma',narrator='Boy, narration',boy='Boy',nana='Nana',chief='Mukhiya',papa='Papa')
SOUNDS=dict(sting='Horror sting',theme='Main theme enters',moan='Ghostly moan',toll='Title toll',step='Footstep with anklet',grab='Hand grabs',growl='Pishach growl',heart='Heartbeat',clink='Bangle clinks',boom='Deep impact',breath='Breath',crawl='Crawling on all fours',crack='Crack',sob='Sob',creak='Door creak',thud='Thud',drip='Drip',tick='Tick',rise='Rising strings',bell='Temple bell, hard strike',soft='Temple bell, soft strike',flamelet='Flame',strain='Rope strains',snap='Snap',lullaby='Lullaby',knock='Knock',ash='Burning to ash, with a moan',birds='Morning birds',home='Warm family melody',ting='Small bright chime',bells='Anklet bells',bolt='Door bolt slides',chain='Chain rattles',gust='Gust of wind',march='Marching feet',stone='Stone scrapes',cloth='Cloth moves',laugh='Pishach laughs',rope='Rope creaks')
for n in range(2,9):
 d=HERE.parent/f'Part{n}/Director';c=json.loads((d/'work/cues.json').read_text());lines=(d/'lines.txt').read_text(encoding='utf8').splitlines()
 after=runpy.run_path(str(d/'plan.py')).get('AFTER',{});rows=[];spoken=[i for i,(a,b) in enumerate(c['speech']) if b>a]
 for k,i in enumerate(spoken):
  a,b=c['speech'][i];nxt=c['speech'][spoken[k+1]][0] if k+1<len(spoken) else c['total'];who=NAMES.get(c['who'][i],c['who'][i])
  if i+1 in after:who='Boy, then '+who
  rows.append((a,['voice',f'{a:.2f}',f'{b:.2f}',f'{nxt-a:.2f}',i+1,who,lines[i]]))
 rows+=[(t,['sound',f'{t:.2f}','','','',SOUNDS.get(k,k),f'strength {g}']) for k,t,g in c['sounds']]
 rows+=[(t,['music',f'{t:.2f}','','','','Mood changes',mood]) for t,_,mood in c['sections']]
 with open(d/'Sound-Timing.csv','w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(['type','start','mouth stops','room until next voice','cue','who or what','text or detail']);w.writerows(r for _,r in sorted(rows,key=lambda r:r[0]))
 print(n,len(spoken),'lines',len(c['sounds']),'sounds',round(c['total'],2),'s','unnamed:',sorted({k for k,_,_ in c['sounds']}-set(SOUNDS)))
