import bpy as b, math, random, os, sys
from math import pi,sin,cos,tau
from mathutils import Vector
from pathlib import Path
b.ops.wm.read_factory_settings(use_empty=True)
sc=b.context.scene
sc.name='SHIFT  /  Electric Lime  •  Aaron Gandi'
sc['Designer']='Aaron Gandi'
sc['Notes']='Independent packaging concept. Rotate each Sleeve around local Z. Render with F12.'
b.context.preferences.filepaths.save_version=0
sc.unit_settings.system='METRIC'
sc.unit_settings.length_unit='MILLIMETERS'
def coll(name):
 c=b.data.collections.new(name);sc.collection.children.link(c);return c
body=coll('01    Aluminium shell');art=coll('02    Rotating sleeves');top=coll('03    Lid and tab');studio=coll('04    Photo studio')
def mat(name,rgb,m,r):
 mtl=b.data.materials.new(name);mtl.use_nodes=True
 p=mtl.node_tree.nodes.get('Principled BSDF')
 for s,v in [('Base Color',(*rgb,1)),('Metallic',m),('Roughness',r)]:p.inputs[s].default_value=v
 mtl.diffuse_color=(*rgb,1)
 return mtl
alu=mat('Spun aluminium',(.58,.62,.68),.9,.23)
silver=mat('Polished rolled edge',(.74,.76,.81),.94,.16)
dark=mat('Score',(.036,.039,.041),.75,.34)
paint=mat('Carbon lacquer',(.006,.007,.009),.48,.3)
acid=mat('Electric lime',(.61,1,.002),.38,.235)
label=mat('SHIFT | printed foil',(.09,.10,.12),.24,.34)
tree=label.node_tree;bs=tree.nodes.get('Principled BSDF')
tex=tree.nodes.new('ShaderNodeTexImage');tex.location=(-590,340)
tex.image=b.data.images.load(os.path.abspath('work/lime.png'));tex.image.pack()
tree.links.new(tex.outputs[0],bs.inputs['Base Color'])
bump=tree.nodes.new('ShaderNodeBump');bump.location=(-220,-420);bump.inputs['Strength'].default_value=.28;bump.inputs['Distance'].default_value=.000065
tree.links.new(tex.outputs[0],bump.inputs['Height']);tree.links.new(bump.outputs[0],bs.inputs['Normal'])
water=mat('Condensation',(.92,.98,1),0,.085)
p=water.node_tree.nodes.get('Principled BSDF');p.inputs['Transmission Weight'].default_value=1;p.inputs['IOR'].default_value=1.333
def obj(name,v,f,material,collection):
 mesh=b.data.meshes.new(name);mesh.from_pydata([tuple(n*.001 for n in xyz) for xyz in v],[],f);mesh.update()
 o=b.data.objects.new(name,mesh);collection.objects.link(o)
 for face in mesh.polygons:face.use_smooth=True
 mesh.materials.append(material)
 return o
def lathe(name,profile,m,collection=body,N=160,xy=(0,0),aspect=1):
 v=[];f=[];uv=[]
 for i,(r,z) in enumerate(profile):
  for j in range(N):
   t=j*tau/N-pi
   v.append((xy[0]+r*sin(t),xy[1]-aspect*r*cos(t),z))
   if i:
    a=(i-1)*N+j;d=(i-1)*N+(j+1)%N
    f.append((a,d,d+N,a+N))
    if m==label:
     u,w=j/N,(j+1)/N;l,h=profile[i-1][1]/124+.5,z/124+.5
     uv.extend([(u,l),(w,l),(w,h),(u,h)])
 o=obj(name,v,f,m,collection)
 if uv:
  layer=o.data.uv_layers.new(name='Print wrap')
  for l,t in zip(layer.data,uv):l.uv=t
 return o
lathe('Pressure vessel',[(26.1,-69),(26.7,-68.6),(27.45,-67.5),(28.3,-66),(28.7,-64.9),(28.82,-63.7),(28.82,62.2),(28.78,63.3),(28.53,64.4),(28.02,65.35),(26.7,66.9),(25.6,68.1),(25.27,69.05),(25.29,70.55),(25.7,71.1)],paint)
lathe('Foot | concave base',[(.001,-67),(7,-67.2),(14,-68),(19,-69.25),(21,-70.9),(21.65,-72),(22.15,-72.68),(22.6,-72.96),(23.4,-73),(24,-72.9),(24.45,-72.5),(24.9,-71.12),(25.28,-70.35),(26.5,-68.42)],alu)
lathe('Double seam',[(25.25,70.1),(25.9,70.28),(26.18,70.55),(26.25,71.15),(26.22,72.05),(26.02,72.55),(25.66,72.88),(25.2,73),(24.87,72.92),(24.53,72.5),(24.46,71.95),(24.4,70),(24.03,69.45),(23.61,69.25),(23.3,69.41)],silver,top)
lathe('Pressed lid',[(23.7,69.22),(23.3,69.22),(22.95,69.5),(22.36,70.65),(21.97,70.86),(21.4,70.83),(21.1,70.7),(20.89,70.56),(20.5,70.56),(20.3,70.68),(19.7,70.77),(.001,70.77)],alu,top)
lathe('Opening | score',[(8.55,70.72),(8.42,70.81),(8.18,70.81),(8.06,70.74)],dark,top,100,(0,-10.1),.95)
lathe('Opening | seal',[(8.1,70.73),(7.91,70.9),(7.6,71.01),(7.1,71.01),(6.8,70.86),(.001,70.86)],alu,top,100,(0,-10.1),.95)
lathe('Pull tab | ring',[(6.41,71.23),(6.87,71.38),(7,71.69),(6.87,72.05),(6.42,72.2),(4.92,72.2),(4.42,72.09),(4.21,71.77),(4.43,71.4),(4.82,71.23),(6.41,71.23)],acid,top,96,(0,8.3),1.23)
lathe('Pull tab | tongue',[(.001,71.09),(6.1,71.09),(6.45,71.25),(6.58,71.62),(6.4,71.93),(6.1,72.04),(.001,72.04)],acid,top,80,(0,-.8),.93)
lathe('Rivet',[(2.3,71.99),(2.28,72.2),(2.01,72.48),(1.76,72.5),(.001,72.5)],silver,top,48)
random.seed(17)
for i in range(3):
 hi=62-i*124/3-.065;lo=hi-124/3+.13
 ring=lathe('Sleeve '+str(i+1),[(28.78,lo),(28.9,lo),(28.98,lo+.07),(29,lo+.19),(29,hi-.19),(28.98,hi-.07),(28.9,hi),(28.78,hi)],label,art,192)
 v=[];f=[];placed=[]
 for j in range(285):
  a=random.uniform(-pi,pi);z=random.uniform(lo+1,hi-1)
  r=.093+.79*random.random()**4
  if abs(a)<.67:r*=.68
  if any((29*(a-u))**2+(z-w)**2<(r+s+.16)**2 for u,w,s in placed):continue
  placed.append((a,z,r));start=len(v);elong=random.uniform(1,1.35)
  for k in range(7):
   t=pi*(.001+.998*k/6)
   for n in range(10):
    h=n*tau/10;rad=28.92+r*.68*cos(t);x=r*sin(t)*cos(h)
    v.append((rad*sin(a)+x*cos(a),-rad*cos(a)+x*sin(a),z+elong*r*sin(t)*sin(h)))
    if k:
     q=start+(k-1)*10+n;e=start+(k-1)*10+(n+1)%10
     f.append((q,q+10,e+10,e))
 drops=obj('Dew '+str(i+1),v,f,water,art);drops.parent=ring
def aim(o,target=(0,0,0)):
 o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
def light(name,xyz,power,w,h,color=(1,1,1)):
 data=b.data.lights.new(name,'AREA');data.shape='RECTANGLE';data.size=w;data.size_y=h;data.energy=power;data.color=color
 o=b.data.objects.new(name,data);studio.objects.link(o);o.location=xyz;aim(o)
light('Key  |  silk',(-.14,-.13,.08),.77,.062,.3)
light('Rim  |  strip',(.10,.03,.045),1,.026,.26,(.83,.92,1))
light('Edge  |  white',(-.07,.095,.07),1.2,.04,.21)
light('Top  |  card',(0,-.015,.18),.6,.16,.06)
light('Fill  |  bounce',(.065,-.19,-.045),.32,.09,.18)
cam=b.data.cameras.new('Product 105mm');cam.lens=105;cam.clip_start=.005
camera=b.data.objects.new('Hero',cam);studio.objects.link(camera);camera.location=(.014,-.504,.076);aim(camera);camera.rotation_euler.rotate_axis('Z',.19);sc.camera=camera
world=b.data.worlds.new('Softbox');world.use_nodes=True;world.node_tree.nodes['Background'].inputs[0].default_value=(.23,.25,.27,1);sc.world=world
sc.render.engine='CYCLES';sc.cycles.samples=16;sc.cycles.use_denoising=True;sc.cycles.max_bounces=6
sc.render.resolution_x=1200;sc.render.resolution_y=1500;sc.render.resolution_percentage=100
sc.view_settings.view_transform='Khronos PBR Neutral'
sc.render.film_transparent=True;sc.render.filepath='//SHIFT.png'
for area in b.context.screen.areas:
 if area.type=='VIEW_3D':
  sp=area.spaces.active;sp.clip_start=.001;sp.overlay.show_overlays=False;sp.shading.color_type='TEXTURE';sp.region_3d.view_distance=.23;sp.region_3d.view_rotation=camera.rotation_euler.to_quaternion();sp.region_3d.view_location=(0,0,0)
for o in studio.objects:o.hide_set(True)
b.ops.wm.save_as_mainfile(filepath=os.path.abspath('outputs/SHIFT.blend'),compress=True)
for o in list(body.objects)+list(art.objects)+list(top.objects):o.select_set(True)
b.ops.export_scene.gltf(filepath=os.path.abspath('outputs/SHIFT.glb'),use_selection=True,export_format='GLB',export_yup=True,export_animations=False,export_image_format='AUTO')
sc.render.filepath=os.path.abspath('outputs/SHIFT.png')
b.ops.render.render(write_still=True)
