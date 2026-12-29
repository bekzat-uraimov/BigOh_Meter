#version 300 es
precision highp float;
uniform vec2 size, pointer, look; uniform float press, wobble; uniform float phase; uniform int mood; out vec4 color;
const float TAU=6.2831853;
float ell(vec3 p,vec3 r){float a=length(p/r),b=length(p/(r*r));return a*(a-1.)/b;}
float cap(vec3 p,vec3 a,vec3 b,float r1,float r2){vec3 pa=p-a,ba=b-a;float h=clamp(dot(pa,ba)/dot(ba,ba),0.,1.);return length(pa-ba*h)-mix(r1,r2,h);}
float smin(float a,float b,float k){float h=max(k-abs(a-b),0.)/k;return min(a,b)-h*h*k*.25;}
float smax(float a,float b,float k){return -smin(-a,-b,k);}
mat2 rot(float a){float s=sin(a),c=cos(a);return mat2(c,-s,s,c);}
float wave(float n){return sin(TAU*phase*n);}
float hop(){return (1.-.8*press)*(mood==0?.12+.16*pow(abs(wave(1.)),1.4):mood==3?-.02+.03*wave(1.):.1+.05*wave(1.));}
float squash(){return (1.-.17*press+wobble)*(mood==0?1.+.045*(abs(wave(1.))*2.-1.):mood==3?1.+.035*wave(1.):mood==2?.965+.015*wave(1.):1.+.015*wave(1.));}
vec2 nearer(vec2 a,vec2 b){return a.x<b.x?a:b;}
vec2 poke;
vec2 map(vec3 p){
  vec2 away=p.xy-poke;p.z+=press*.6*exp(-dot(away,away)/.2)*smoothstep(-.4,.3,p.z);p.xy/=1.+.09*press;
  float down=mood==3?-.14:0.;
  vec3 b=p-vec3(0,down,0);
  float kk=.14,puff=.012*wave(1.);
  float body=length(b-vec3(0,.0,-.05))-.8;
  body=smin(body,length(b-vec3(-.14,.5,-.05))-.6-puff,kk);
  body=smin(body,length(b-vec3(.6,.3,-.08))-.46+puff,kk);
  body=smin(body,length(b-vec3(-.84,-.1,-.05))-.5+puff,kk);
  body=smin(body,length(b-vec3(1.,-.24,-.05))-.42-puff,kk);
  body=smin(body,ell(b-vec3(0,-.45,-.03),vec3(1.12,.5,.64)),kk);
  body=smax(body,b.z-.62,.3);
  vec2 r=vec2(body,1.);
  if(mood==0){float g=.05+.05*max(0.,wave(2.));vec3 c=vec3(1.36,.92,.2);
    for(int i=0;i<3;i++){float a=-.2+float(i)*.62;vec3 d=vec3(sin(a),cos(a),0);r=nearer(r,vec2(cap(p,c+d*.14,c+d*(.2+g*2.6),.045,.045),4.));}}
  if(mood==1){r=nearer(r,vec2(length(p-vec3(1.1,1.0+.05*wave(1.),.1))-.09,6.));r=nearer(r,vec2(length(p-vec3(1.36,1.32+.07*wave(1.),.1))-.15,6.));}
  if(mood==2)for(int i=0;i<4;i++){float s=fract(phase*2.+float(i)*.37);vec3 q=p-vec3(-.62+.4*float(i),-.92-.62*s,.12);q.y*=.55;float z=.062*smoothstep(0.,.12,s)*(1.-smoothstep(.8,1.,s));if(z>.012)r=nearer(r,vec2(length(q)-z,3.));}
  if(mood==3)for(int i=0;i<2;i++){float s=fract(phase+float(i)*.5),k=.09+.1*s;vec3 q=p-vec3(1.+.5*s,.72+.9*s,.1);
    float w=.042*smoothstep(.05,.14,s)*(1.-smoothstep(.84,.98,s));
    float z=min(min(cap(q,vec3(-k,k,0),vec3(k,k,0),w,w),cap(q,vec3(k,k,0),vec3(-k,-k,0),w,w)),cap(q,vec3(-k,-k,0),vec3(k,-k,0),w,w));if(w>.012)r=nearer(r,vec2(z,6.));}
  return r;}
float seg(vec2 p,vec2 a,vec2 b){vec2 pa=p-a,ba=b-a;return length(pa-ba*clamp(dot(pa,ba)/dot(ba,ba),0.,1.));}
float arc(vec2 p,float r,float a){p.x=abs(p.x);vec2 s=vec2(sin(a),cos(a));return s.y*p.x>s.x*p.y?length(p-s*r):abs(length(p)-r);}
float ink(float d){return smoothstep(.008,-.008,d);}
vec4 face(vec3 q){
  vec2 u=q.xy-vec2(0,mood==3?-.06:.08);vec2 e=vec2(abs(u.x),u.y);vec4 c=vec4(1.,.55,.45,.6*smoothstep(.17,.02,length((e-vec2(.5,-.17))/vec2(1.3,.9))));
  vec4 dark=vec4(.07,.08,.11,1);float x=.3;
  if(press>.3){c=mix(c,dark,ink(min(seg(e,vec2(.42,.13),vec2(.24,.04)),seg(e,vec2(.24,.04),vec2(.42,-.05)))-.03));c=mix(c,dark,ink(length((u-vec2(0,-.2))/vec2(1.,1.2))-.07));}
  else if(mood==0){c=mix(c,dark,ink(arc(e-vec2(x,.02),.11,1.25)-.032));vec2 m=u-vec2(0,-.12);float o=max(length(m/vec2(1.,1.15))-.15,m.y);c=mix(c,dark,ink(o));c=mix(c,vec4(.95,.4,.38,1),ink(max(o,length(m-vec2(0,-.18))-.09)));}
  else if(mood==3){c=mix(c,dark,ink(arc((e-vec2(x,.05))*vec2(1,-1),.11,1.15)-.028));c=mix(c,dark,ink(arc((u-vec2(0,-.12))*vec2(1,-1),.055,1.1)-.022));}
  else{float open=mood==1&&fract(phase+.35)>.93?.1:1.;vec2 look=mood==1?vec2(.05*wave(1.),.03):vec2(0,-.02);vec2 p=vec2(u.x-sign(u.x)*x,u.y-.07)-look;
    c=mix(c,dark,ink(length(p/vec2(1,1.25*open))-.125));if(open>.5){c=mix(c,vec4(1),ink(length(p-vec2(.04,.06))-.042));}
    vec2 br=e-vec2(x,.33);br*=rot(mood==1?.12:.42);c=mix(c,dark,ink(max(abs(br.y)-.02,abs(br.x)-.09)));
    c=mix(c,dark,ink(mood==1?arc((u-vec2(.02,-.12))*vec2(1,-1),.075,1.)-.022:arc(u-vec2(0,-.25),.1,1.05)-.024));}
  return c;}
vec3 base(float m,vec3 q){return m<1.5?(mood==2?vec3(.8,.85,.93):vec3(.985,.975,.94)):m<3.5?vec3(.36,.68,.86):m<4.5?vec3(.76,.98,.56):vec3(.66,.865,.8);}
vec3 light(vec3 c,vec3 n,vec3 v,float ao,float m,float sh){
  vec3 l=normalize(vec3(-.5,.85,.75)),h=normalize(l-v);float d=max(0.,dot(n,l)*.5+.5);d=d*d*sh;
  float rim=pow(1.-max(0.,dot(n,-v)),3.);
  vec3 o=c*(vec3(1.,.97,.92)*d*1.12+mix(vec3(.3,.3,.42),vec3(.5,.56,.7),n.y*.5+.5)*.62*ao);
  if(m<1.5)o+=vec3(.5,.6,1.)*rim*.42;
  o+=pow(max(0.,dot(n,h)),m<1.5?26.:50.)*(m<1.5?.3:m<2.5?.06:.45)*sh;return o;}
bool box(vec3 o,vec3 d,out float a,out float b){vec3 lo=vec3(-1.65,-1.75,-1.1),hi=vec3(2.,1.95,1.35),t0=(lo-o)/d,t1=(hi-o)/d,mn=min(t0,t1),mx=max(t0,t1);a=max(max(mn.x,mn.y),max(mn.z,0.));b=min(mx.x,min(mx.y,mx.z));return b>a;}
// From the screen into the cloud's own space, where it stands still.
void enter(vec2 f,out vec3 o,out vec3 d){
  vec2 uv=(f-.5*size)/size.y;o=vec3(0,.55,7.);d=normalize(vec3(uv*.62,-1.));d.yz*=rot(-.055);}
void turn(inout vec3 o,inout vec3 d){
  float yaw=(mood==1?.32:.26)*(1.-min(1.,length(look)*2.))+.5*look.x+(mood==0?.1*wave(1.):mood==1?.16*wave(1.):mood==2?.035*wave(6.)*step(.5,fract(phase)):0.);
  float tilt=mood==0?.06*wave(1.):mood==1?-.07+.03*wave(1.):mood==3?.05*wave(1.):0.;float s=squash();
  vec3 c=vec3(0,-1.22,0);o-=c+vec3(0,hop(),0);o.xy*=rot(tilt);d.xy*=rot(tilt);o.xz*=rot(yaw);d.xz*=rot(yaw);
  vec3 m=vec3(0,1.2,0);o-=m;o.yz*=rot(.3*look.y);d.yz*=rot(.3*look.y);o+=m;
  vec3 sc=vec3(1./sqrt(s),s,1./sqrt(s));o=o/sc+c;d=normalize(d/sc);}
vec4 shade(vec2 f){
  vec3 o,d;enter(f,o,d);
  float ga=(-1.24-o.y)/d.y;vec3 g=o+d*ga;float dark=.5*(1.-1.6*hop())*exp(-dot(g.xz/vec2(.85,.6),g.xz/vec2(.85,.6)));vec4 back=vec4(0.,0.,0.,d.y<0.?dark:0.);
  turn(o,d);
  float a,b;if(!box(o,d,a,b))return back;vec3 v=d;
  float t=a;vec2 h;bool hit=false;for(int i=0;i<150;i++){h=map(o+d*t);if(h.x<.0012){hit=true;break;}t+=h.x*(press>.01?.55:.85);if(t>b)break;}
    if(!hit)return back;vec3 p=o+d*t;vec2 e=vec2(1,-1)*.0015;
    vec3 n=normalize(e.xyy*map(p+e.xyy).x+e.yyx*map(p+e.yyx).x+e.yxy*map(p+e.yxy).x+e.xxx*map(p+e.xxx).x);
    float ao=1.;for(int i=1;i<5;i++){float r=.07*float(i);ao-=(r-map(p+n*r).x)*.95/float(i);}
    vec3 l=normalize(vec3(-.5,.85,.75));float sh=1.,q=.04;for(int i=0;i<14;i++){float m=map(p+l*q).x;sh=min(sh,.5+.5*m/(.14*q));if(sh<.01)break;q+=clamp(m,.03,.16);}sh=mix(.55,1.,smoothstep(0.,1.,max(sh,0.)));
    vec3 col=base(h.y,p);if(h.y<1.5){vec4 f=n.z>.25&&p.z>.2?face(p):vec4(0);float k=clamp(n.y*.55+.6+n.x*-.12,0.,1.);col=mix(vec3(.42,.68,.84),col,smoothstep(.05,.75,k));col=mix(col,f.rgb,f.a);}
    return vec4(light(col,n,v,clamp(ao,.25,1.),h.y,sh),1.);
}
void main(){vec3 po,pd;enter(pointer,po,pd);turn(po,pd);poke=(po+pd*((.6-po.z)/pd.z)).xy;vec4 s=vec4(0);for(int x=0;x<2;x++)for(int y=0;y<2;y++){vec4 c=shade(gl_FragCoord.xy+vec2(float(x),float(y))*.5-.25);c.rgb=pow(clamp(c.rgb,0.,1.),vec3(.86));s+=vec4(c.rgb*c.a,c.a);}color=s*.25;}
