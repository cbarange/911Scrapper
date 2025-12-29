((W,Do)=>{var t='tag',i='api',sh='/',ad='ad',cm='com',U=(S)=>S==(()=>{})(),
aS=(S,T,W)=>S+(U(T)||U(W)?'':(S.indexOf('?')<0?'?':'&')+T+'='+W),aP=(S,U,W)=>{for(W in U)S=aS(S,W,U[W]);return S},
X=(S,T)=>{T=Do.createElement('script');T.src=aS('https://'+S,'cb',Date.now());T.async=!0;Do.body.appendChild(T);W.setTimeout(()=>T.remove(),5e3)},
R=(S,T,V)=>{var B='db',D=(S)=>W[B+'lock'][S],V=(S)=>U(D(S))?0:T[S]=D(S);T=T||{};T=(typeof T=='object')?T:{reason:T};
S='storage.google'+i+'s.'+cm+sh+'lbc'+B+sh+S;V('U');V('C');V('S');V('V');V('I');V('T');S=aP(S,T);X(S)},
St=()=>{var T={},L=(S)=>location.pathname.slice(S?1:0);if(/^mes|^compte|^depo/.test(L(1)))return R('psp');
T.o=2878*2+'0'+4888134*2+''+4512*2;T['up'+i]=!0;X(aP('bt'+'load'+'er.'+cm+sh+t,T))};St()})(window,document);