const pp=require('puppeteer-core');const {execSync}=require('child_process');const fs=require('fs');
(async()=>{const [W,H,out]=[+process.argv[2],+process.argv[3],process.argv[4]];
const b=await pp.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox','--allow-file-access-from-files']});
const p=await b.newPage();await p.setViewport({width:W,height:H});
await p.goto('file://'+__dirname+'/fgs-logo-anim.html');await p.evaluate(s=>init(s),W==H);
const d=`/tmp/fr_${W}`;fs.rmSync(d,{recursive:true,force:true});fs.mkdirSync(d);
for(let i=0;i<105;i++){await p.evaluate(t=>render(t),i/30);await p.screenshot({path:`${d}/${String(i).padStart(4,'0')}.png`});}
await b.close();
execSync(`ffmpeg -y -loglevel error -framerate 30 -i ${d}/%04d.png -c:v libx264 -preset slow -crf 22 -pix_fmt yuv420p -movflags +faststart ${out}`);
fs.copyFileSync(`${d}/0078.png`,out.replace('.mp4','-poster.png'));})();
