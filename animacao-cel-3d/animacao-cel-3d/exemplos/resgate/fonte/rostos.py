"""Original faces of Farol. Independent input for Blender 5.x."""
from pathlib import Path

# Palette, skull/cheek dimensions and local deviations from the Zelva study.
# The order of the factors is width, depth, nose, wing, eye opening,
# corner of the eyes, eyebrow arch, thickness, jaw and lip width.
FICHAS={
 'NINA':('bd7550 bc5341 944132 6c3333 7f3236 ab4944 44242a 271925 150f1b 5d3a36 975345',134,101,(1.004,.969,.77,1.16,.895,1.3,4.5,3.,-.04,32)),
 'BENTO':('a95b3e a03d2c 7d3027 5a282b 672930 944232 4c3227 1c1722 100e19 45313b 7e5040',143,116,(1.17,1.097,1.19,1.22,.69,-1.5,-3.,7.,.18,39)),
 'CAIO':('d38b61 c75b47 a54737 773e35 a04c39 be6149 67402c 33202a 211622 6b3836 9a563b',126,88,(1.009,.917,.58,1.02,1.04,-.66,2.45,3.,.08,28)),
 'MARA':('edaa7f e46d5c bc603b 8e4036 a5403c d65a4a 475044 9d4030 5c2530 c15f36 eb9050',135,107,(.972,1.028,1.,.87,.82,3.,5.,3.6,-.05,34)),
}

def criar(id,colecao):
    pal,coroa,queixo,forma=FICHAS[id]
    env=dict(ID=id,grupo=colecao,coroa=coroa,queixo=queixo,forma=forma,pal=pal.split())
    for nome in ('base','pele','expressao','cabelo'):
        arquivo=Path(__file__).with_name('face')/(nome+'.py')
        exec(compile(arquivo.read_text(),str(arquivo),'exec'),env)
    return env['head'],env['ctrl']
