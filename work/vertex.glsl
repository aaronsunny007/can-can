layout(location=0) in vec3 pos;layout(location=1) in vec3 norm;layout(location=2) in vec2 tex;
uniform vec3 angle;uniform vec2 size;
out vec2 uv;out vec3 N;out vec3 P;
mat2 rot(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
vec3 turn(vec3 p){p.zx=rot(angle.y)*p.zx;p.yz=rot(angle.x)*p.yz;p.xy=rot(angle.z)*p.xy;return p;}
void main(){uv=tex;N=turn(norm);P=turn(pos)*11.13;gl_Position=vec4(P.xy*size+vec2(0.,.035),-P.z*.6,1.-P.z*.103);}
