in vec3 N;in vec3 P;in vec2 uv;uniform sampler2D art;uniform int m;out vec4 frag;
float strip(float x,float a,float w){return exp(-pow(abs(x-a)/w,2.));}
void main(){
 vec3 n=normalize(N),v=normalize(vec3(0,0,9.7)-P),r=reflect(-v,n);
 float X=n.x+.17*n.y;float fres=pow(1.-clamp(dot(n,v),0.,1.),3.);
 float light=.175*strip(X,-.5,.16)+.075*strip(X,.22,.2)+.44*strip(X,.86,.091)+.42*strip(X,-.94,.065)+.45*pow(max(n.y,0.),6.);
 float speck=(fract(sin(dot(gl_FragCoord.xy,vec2(12.989,78.233)))*43758.545)-.5)*.024;
 vec3 c=vec3(.042,.048,.057);
 if(m==3)c=texture(art,uv).rgb;
 if(m==6)c=vec3(.8,1.,.01);
 c=c*(.45+.57*max(0.,dot(n,normalize(vec3(-.15,.38,1.))))+.09*n.y)+light*vec3(.93,.97,1.)+.14*fres+speck;
 if(m==1||m==4||m==5){
 float a=atan(r.x,r.z);
 float env=.43+.15*sin(a*4.)+.24*sin(a*8.)+.26*r.y+.43*strip(r.y,.61,.2)+.61*strip(r.y,-.8,.08)+.52*strip(X,.6,.19);
 c=vec3(.94,.97,1.)*(.14+max(0.,env))*(m==5?.22:1.)+speck;
 }
 if(m==2){if(dot(n,v)<.02)discard;float k=pow(max(dot(n,normalize(vec3(-.47,.64,.7))),0.),18.)+pow(max(dot(n,normalize(vec3(.6,-.64,.5))),0.),9.);
 frag=vec4(vec3(.06+k*1.7+fres*.7),.27+.6*k+.23*fres);return;}
 frag=vec4(c,1.);
}
