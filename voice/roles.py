"""Create cached female dialogue in isolation from narration and legacy takes."""
from pathlib import Path
from hashlib import sha256
import json,sys
ROOT=Path(__file__).resolve().parent
CONFIG=json.loads((ROOT/'cast.json').read_text(encoding='utf8'))
def resolve(directory):
    directory=Path(directory).resolve()
    local=directory/'speakers.json'
    spec=json.loads(local.read_text(encoding='utf8')) if local.exists() else CONFIG['episodes'].get(directory.name,{}) if directory.parent==ROOT.parent/'Pishach' else {}
    script=(directory/'lines.txt').read_text(encoding='utf8').splitlines()
    for cue,value in spec.items():
        item={'role':value} if isinstance(value,str) else value
        role=item['role']
        model=CONFIG['roles'][role]
        line=script[int(item.get('line',cue))-1]
        text=item.get('quote',line)
        if not text or text not in line:raise ValueError((cue,text,line))
        reading=item.get('reading',text)
        speed=item.get('speed',.93)
        segment=item.get('segment')
        params=[model,reading,speed,1]
        if segment:params.append(segment)
        key=sha256(json.dumps(params,ensure_ascii=False).encode()).hexdigest()[:14]
        file=ROOT/'takes'/f'{model}-{key}.wav'
        yield int(cue),dict(text=text,reading=reading,role=role,speed=speed,model=model,file=file,segment=segment)
def generate(folders):
    from hindi import Voice,save
    (ROOT/'takes').mkdir(exist_ok=True)
    engine=None
    for folder in folders:
        for cue,item in resolve(folder):
            file=item['file']
            if file.exists():continue
            if engine is None:engine=Voice()
            print(Path(folder).name,cue,file.name,flush=True)
            data=engine.speak(item['reading'],item['model'],item['speed'])
            if item['segment']:
                start,end=[round(t*24000) for t in item['segment']]
                if not 0<=start<end<=len(data):raise ValueError('Invalid take segment')
                data=data[start:end]
            temp=file.with_suffix('.tmp')
            save(temp,data)
            temp.replace(file)
if __name__=='__main__':
    generate(sys.argv[1:] or [ROOT.parent/'Pishach'/name for name in CONFIG['episodes']])
