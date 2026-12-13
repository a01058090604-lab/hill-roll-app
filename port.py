# 웹 게임(hill-roll/index.html) → 앱(www/index.html) 옮기기. 앱 전용 기능을 덧붙임.
import re,sys
WEB='/home/claude/hill-roll/index.html';OUT='/home/claude/hill-roll-repo/www/index.html'
s=open(WEB).read()
def R(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n:sys.exit(f'anchor x{c}: {a[:90]}')
    s=s.replace(a,b)
T=lambda f:open('/tmp/ts/'+f).read()
R('content="width=device-width,initial-scale=1,viewport-fit=cover"','content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover"')
R('<link rel="preconnect" href="https://fonts.googleapis.com">\n<link href="https://fonts.googleapis.com/css2?family=Jersey+10&family=Jua&display=swap" rel="stylesheet">',
  '<link rel="stylesheet" href="fonts/jua.css"><style>@font-face{font-family:\'Jersey 10\';src:url(fonts/Jersey10.woff2) format(\'woff2\')}</style>')
R('인터넷 연결을 확인하고 새로고침해 주세요.','앱을 다시 실행해 주세요.')
R('url(https://cdn.jsdelivr.net/npm/galmuri@2.40.3/dist/Galmuri11-Bold.woff2)','url(fonts/Galmuri11-Bold.woff2)')
# 버튼 스타일 + 글자 선택 막기
i=s.index('</style>',s.index('#shop'));s=s[:i]+'\n'+T('app_css.txt')+'\nbody{-webkit-user-select:none;user-select:none;-webkit-tap-highlight-color:transparent}\n'+s[i:]
R('<p id="newBest" hidden></p></div>','<p id="newBest" hidden></p><button id="revive">▶ 광고 보고 이어하기</button></div>')
R('<div class="ov" id="over"','<div class="ov" id="fakeAd" hidden style="z-index:40"><div class="card"><h1>광고</h1><p>웹에서는 광고 대신 2초 기다려요.<br>앱에서는 실제 광고가 나와요.</p></div></div>\n<div class="ov" id="over"')
R('<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>','<script>\n'+T('app_err.txt')+'\n</script>\n<script src="capacitor-core.js"></script>\n<script src="three.min.js"></script>')
R("$('stage').append(renderer.domElement);const cv=renderer.domElement;","$('stage').append(renderer.domElement);const cv=renderer.domElement;cv.addEventListener('webglcontextlost',()=>__showErr('WebGL 화면이 꺼졌어요 (context lost)'));")
R("const om=new THREE.InstancedMesh(box,matO,parts.length);","const om=new THREE.InstancedMesh(box,matO,parts.length);om.frustumCulled=false;")
R("let shardMesh=null;if(items.length){shardMesh=makeShard(items,g)}","terr.frustumCulled=wat.frustumCulled=mud.frustumCulled=false;let shardMesh=null;if(items.length){shardMesh=makeShard(items,g)}")
R("function buzz(ms){try{if(!muted&&!(typeof vibeOff!=='undefined'&&vibeOff)&&navigator.vibrate)navigator.vibrate(ms)}catch(e){}}","function buzz(ms){if(muted||(typeof vibeOff!=='undefined'&&vibeOff))return;try{if(Haptics)Haptics.vibrate({duration:ms});else if(navigator.vibrate)navigator.vibrate(ms)}catch(e){}}")
R("let shards=200,owned=['basic'],equipped='basic';","const DEV=false; // 테스트할 때 true로 바꾸면 조각 200개로 시작하고 테스트 버튼이 보여요\nlet shards=DEV?200:0,owned=['basic'],equipped='basic';")
R("$('refill').onclick=()=>addShards(200);","$('refill').onclick=()=>addShards(200);if(!DEV)$('refill').parentElement.remove();")
R("$('refillG').onclick=()=>{gems+=30;saveHat();updHat()};","$('refillG').onclick=()=>{gems+=30;saveHat();updHat()};if(!DEV)$('refillG').parentElement.remove();")
R("let endScore=0,runShards=0,","let lastSafe={x:0,y:0},revived=false,endScore=0,runShards=0,")
R("runShards=0;farY=0;nearDone=new Set();","runShards=0;farY=0;lastSafe={x:0,y:0};revived=false;nearDone=new Set();")
R("let lastScore=-1;function curScore()",T('app_cap.txt')+"\nlet lastScore=-1;function curScore()")
R("if(stillT>(slope<S.roll*1.1?.25:.6)){ball.vx=ball.vy=0;state='ready'}","if(stillT>(slope<S.roll*1.1?.25:.6)){ball.vx=ball.vy=0;state='ready';lastSafe={x:ball.x,y:ball.y}}")
R("catch(e){}$('over').hidden=false;document.body.classList.add('title');","catch(e){}$('revive').hidden=revived;$('over').hidden=false;document.body.classList.add('title');")
R('requestAnimationFrame(loop);\n}}',T('app_rev.txt')+'\nrequestAnimationFrame(loop);\n}}')
open(OUT,'w').write(s);print('ok',len(s))
