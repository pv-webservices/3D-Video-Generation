"""Export V4's procedural horse profiles, without importing its desktop renderer."""
import ast, json, math, types, pathlib
import numpy as np
path=pathlib.Path("meu-caramelo/fonte/cavalo.py")
tree=ast.parse(path.read_text(encoding='utf8'))
fn=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='criar')
# Only evaluate the local shape recipe, with data collectors replacing all scene operations.
class Node:
    def __init__(self,name,material=None,parent=None,location=(0,0,0),**params):
        self.i=len(parts)
        self.location=types.SimpleNamespace(x=location[0],y=location[1],z=location[2])
        self.rotation_euler=types.SimpleNamespace(x=0,y=0,z=0)
        self.data=dict(name=name,parent=parent.i if parent else -1,color=material,**params)
        parts.append(self)
    def __setitem__(self,k,v):pass
def egg(n,p,r,c,pa,ang=0):
    a=Node(n,c,pa,p,egg=r)
    a.rotation_euler.y=ang
    return a
def line(n,p,r,c,pa,weights=None,cy=False):
    return Node(n,c,pa,line=p,r=r,widths=weights,closed=cy)
def skin(n,rows,col,pa,xaxis=False,seg=24,sub=1):
    return Node(n,col,pa,profiles=rows,axis=xaxis,segments=seg)
parts=[]
context=dict(obj=Node,skin=skin,line=line,egg=egg,m=types.SimpleNamespace(group=lambda x:None),np=np,cos=math.cos,sin=math.sin,pi=math.pi)
exec(compile(ast.Module(body=[fn],type_ignores=[]),str(path),'exec'),context)
context['criar']()
labels="Caramelo|Breathing|Back and ribs|Front leg|Shoulder|Front muscle|White sock|Hoof|Coronet|Tendon|Hind leg|Hind muscle|Hock|Rump hair|Tail|Tail lock|Neck|Throat|Mane|Head|Face|Cheek|Muzzle pivot|Muzzle|Chin|Lower lip|Blaze|Ear -1|Ear tip|Inner ear|Brow ridge|Eye -1|Eye socket|Sclera|Iris|Pupil|Catchlight|Eyelid|Brow|Nostril wing|Nostril rim|Nostril|Ridge|Mouth|Face line|Ear 1|Eye 1|Forelock|Halter|Strap|Cheek strap|Buckle".split('|')
names=list(dict.fromkeys(p.data["name"] for p in parts))
if __name__=='__main__':
    print(f'Exporting {len(parts)} components across {len(names)} named features.')
    assert len(names)==len(labels)
    for p in parts:
        p.data.update(name=labels[names.index(p.data['name'])],pos=list(vars(p.location).values()),rot=list(vars(p.rotation_euler).values()))
    pathlib.Path("caramelo/assets/horse.json").write_text(json.dumps([p.data for p in parts],separators=(',',':')),encoding='utf8')

