// Render the Director covers with one shared series title and eight distinct labels.
import {readFileSync,writeFileSync} from 'node:fs';
import {execFileSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';
process.chdir(fileURLToPath(new URL('.',import.meta.url)));
const indices=process.argv.slice(2).map(Number);
for(const n of indices.length?indices:[1,2,3,4,5,6,7,8]){
  if(!Number.isInteger(n)||n<1||n>8)throw Error('Episode number must be 1–8');
  const source='../../Part'+n+'/Director/work/';
  const template=readFileSync(source+'Cover.ass','utf8');
  const base=template.slice(0,template.indexOf('Dialogue:'));
  const hook=template.trim().split('}').at(-1);
  const handle=template.match(/\\pos\(360,62\)\}([^\r\n]+)/)[1];
  const event=(tags,txt,style='Story')=>'Dialogue: 0,0:00:00.00,0:00:02.00,'+style+',,0,0,0,,{'+tags+'}'+txt+'\n';
  const plate=(color,shape,border=0)=>event('\\an7\\pos(0,0)\\p1\\shad0\\bord'+border+'\\1c&H'+color+'&',shape);
  const label=base
    +event('\\an8\\pos(360,30)\\fs29',handle,'Mark')
    +plate('5FBDF7','m 95 1087 l 205 1085 210 1087 205 1089 95 1087 m 510 1087 l 515 1085 625 1087 515 1089 510 1087 m 215 1087 l 222 1080 229 1087 222 1094 215 1087 m 491 1087 l 498 1080 505 1087 498 1094 491 1087')
    +plate('5FBDF7','m 231 1087 l 256 1050 464 1050 489 1087 464 1124 256 1124 231 1087',2)
    +plate('110D79','m 235 1087 l 258 1053 462 1053 485 1087 462 1121 258 1121 235 1087')
    +plate('0D0951','m 235 1087 l 485 1087 462 1121 258 1121 235 1087')
    +event('\\an5\\pos(360,1086)\\fnImpact\\b0\\fs67\\fsp2\\bord1.6\\shad1.6\\1c&HE7F5FF&','Part-'+n)
    +event('\\an5\\pos(360,1174)\\fs46\\bord2.5\\shad1\\1c&HD8EBFF&',hook);
  writeFileSync('Part-'+n+'.ass',label);
  const filter="[0:v]scale=1080:1920:flags=lanczos,setsar=1,format=yuv444p,geq=lum='lum(X,Y)*(1-0.89*clip((Y-1060)/540,0,1)^1.3-0.18*clip((230-Y)/230,0,1))':cb='128+(cb(X,Y)-128)*(1-0.73*clip((Y-1100)/530,0,1))':cr='128+(cr(X,Y)-128)*(1-0.66*clip((Y-1100)/530,0,1))'[art];[1:v]scale=990:-1:flags=lanczos,format=rgba[title];[art][title]overlay=x=(W-w)/2:y=1224:format=yuv444,ass=Part-"+n+".ass:shaping=complex,format=yuvj444p[out]";
  const lift=[0,74,92,66,26,50,0,82,48][n];
  const layout=lift ? filter.replace('setsar=1,format=yuv444p,','setsar=1,format=yuv444p,crop=1080:'+(1920-lift)+':0:'+lift+',pad=1080:1920:0:0,fillborders=bottom='+lift+':mode=smear,') : filter;
  execFileSync('ffmpeg',['-v','error','-y','-i',source+'cover-frame.jpg','-i','Pishachon-Ka-Gaon.png','-filter_complex',layout,'-map','[out]','-frames:v','1','-q:v','1','Part-'+n+'.jpg']);
}
