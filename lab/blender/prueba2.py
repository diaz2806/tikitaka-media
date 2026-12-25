import bpy, bmesh, math, time, sys
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
def mat(name,col,rough=0.5,emit=None):
    m=bpy.data.materials.new(name);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=rough;return m
# grass with procedural stripes + noise
g=bpy.data.materials.new('grass');g.use_nodes=True;nt=g.node_tree;b=nt.nodes['Principled BSDF']
tc=nt.nodes.new('ShaderNodeTexCoord');sep=nt.nodes.new('ShaderNodeSeparateXYZ');mth=nt.nodes.new('ShaderNodeMath');mth.operation='SINE'
mul=nt.nodes.new('ShaderNodeMath');mul.operation='MULTIPLY';mul.inputs[1].default_value=0.8
nz=nt.nodes.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=60
mix=nt.nodes.new('ShaderNodeMix');mix.data_type='RGBA';mix.inputs[6].default_value=(0.035,0.16,0.03,1);mix.inputs[7].default_value=(0.08,0.30,0.05,1)
add=nt.nodes.new('ShaderNodeMath');add.operation='ADD'
nt.links.new(tc.outputs['Generated'],sep.inputs[0]);nt.links.new(tc.outputs['Object'],sep.inputs[0])
nt.links.new(sep.outputs['Y'],mul.inputs[0]);nt.links.new(mul.outputs[0],mth.inputs[0])
gt=nt.nodes.new('ShaderNodeMath');gt.operation='GREATER_THAN';gt.inputs[1].default_value=0;nt.links.new(mth.outputs[0],gt.inputs[0]);m2=nt.nodes.new('ShaderNodeMath');m2.operation='MULTIPLY_ADD';m2.inputs[1].default_value=0.35;m2.inputs[2].default_value=0.0;nt.links.new(nz.outputs['Fac'],m2.inputs[0]);nt.links.new(gt.outputs[0],add.inputs[0]);nt.links.new(m2.outputs[0],add.inputs[1])
nt.links.new(add.outputs[0],mix.inputs[0]);nt.links.new(mix.outputs[2],b.inputs['Base Color'])
b.inputs['Roughness'].default_value=0.9
bump=nt.nodes.new('ShaderNodeBump');bump.inputs['Strength'].default_value=0.4;nt.links.new(nz.outputs['Fac'],bump.inputs['Height']);nt.links.new(bump.outputs[0],b.inputs['Normal'])
bpy.ops.mesh.primitive_plane_add(size=80);bpy.context.object.data.materials.append(g)
# white lines
white=mat('white',(0.9,0.9,0.9),0.6)
for x0,y0,sx,sy in [(0,8,22,0.12),(-11,4,0.12,8),(11,4,0.12,8),(0,10.5,9,0.12)]:
    bpy.ops.mesh.primitive_plane_add(size=1,location=(x0,y0,0.005));o=bpy.context.object;o.scale=(sx,sy,1);o.data.materials.append(white)
# goal
for x in (-3.66,3.66):
    bpy.ops.mesh.primitive_cylinder_add(radius=0.06,depth=2.44,location=(x,12,1.22));bpy.context.object.data.materials.append(white)
bpy.ops.mesh.primitive_cylinder_add(radius=0.06,depth=7.44,location=(0,12,2.44),rotation=(0,math.pi/2,0));bpy.context.object.data.materials.append(white)
net=mat('net',(0.95,0.95,0.95),0.8);bpy.ops.mesh.primitive_plane_add(size=1,location=(0,13.2,1.22),rotation=(math.pi/2,0,0));o=bpy.context.object;o.scale=(7.3,2.44,1)
w=o.modifiers.new('w','WIREFRAME');w.thickness=0.015;sub=o.modifiers.new('s','SUBSURF');o.modifiers.move(1,0);sub.subdivision_type='SIMPLE';sub.levels=5;o.data.materials.append(net)
# ball: truncated icosahedron
bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=0,radius=1)
bmesh.ops.bevel(bm,geom=bm.verts[:],offset=0.33,offset_type='PERCENT',affect='VERTICES') if False else None
res=bmesh.ops.bevel(bm,geom=list(bm.verts),offset=1/3,offset_type='OFFSET',affect='VERTICES',segments=1)
me=bpy.data.meshes.new('ball');bm.to_mesh(me);ball=bpy.data.objects.new('ball',me);sc.collection.objects.link(ball)
blk=mat('blk',(0.02,0.02,0.02),0.35);wht=mat('wht',(0.92,0.92,0.9),0.35);me.materials.append(wht);me.materials.append(blk)
for p in me.polygons: p.material_index=1 if len(p.vertices)==5 else 0
s=ball.modifiers.new('s','SUBSURF');s.levels=2;s.render_levels=2;c=ball.modifiers.new('c','CAST');c.factor=1
ball.scale=(0.22,)*3;ball.location=(0.6,-0.5,0.22);bpy.ops.object.select_all(action='DESELECT');ball.select_set(True);bpy.context.view_layer.objects.active=ball;bpy.ops.object.shade_smooth()
# wall players: capsule bodies
red=mat('red',(0.7,0.04,0.03),0.5);skin=mat('skin',(0.8,0.55,0.4),0.5);blackm=mat('sh',(0.05,0.05,0.05),0.6)
for i,x in enumerate([-1.6,-0.8,0,0.8]):
    bpy.ops.mesh.primitive_cylinder_add(radius=0.25,depth=1.0,location=(x,8.5,1.1));o=bpy.context.object;o.data.materials.append(red);bv=o.modifiers.new('b','BEVEL');bv.width=0.1;bv.segments=4;bpy.ops.object.shade_smooth()
    bpy.ops.mesh.primitive_cylinder_add(radius=0.2,depth=0.65,location=(x,8.5,0.33));o=bpy.context.object;o.data.materials.append(blackm)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.2,location=(x,8.5,1.85));o=bpy.context.object;o.data.materials.append(skin);bpy.ops.object.shade_smooth()
# keeper
yel=mat('yel',(0.9,0.7,0.05),0.5)
bpy.ops.mesh.primitive_cylinder_add(radius=0.27,depth=1.0,location=(-1.2,11.6,1.1));bpy.context.object.data.materials.append(yel)
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.2,location=(-1.2,11.6,1.85));bpy.context.object.data.materials.append(skin)
crowd=bpy.data.materials.new('crowd');crowd.use_nodes=True;cn=crowd.node_tree;cb=cn.nodes['Principled BSDF']
vor=cn.nodes.new('ShaderNodeTexVoronoi');vor.inputs['Scale'].default_value=90;ramp=cn.nodes.new('ShaderNodeValToRGB')
e=ramp.color_ramp.elements;e[0].color=(0.06,0.06,0.08,1);e[1].color=(0.6,0.1,0.08,1);e.new(0.5).color=(0.9,0.85,0.8,1);e.new(0.25).color=(0.1,0.15,0.5,1)
cn.links.new(vor.outputs['Color'],ramp.inputs[0]);cn.links.new(ramp.outputs[0],cb.inputs['Base Color']);cb.inputs['Roughness'].default_value=0.9
bpy.ops.mesh.primitive_cylinder_add(radius=45,depth=14,location=(0,0,5),vertices=96);o=bpy.context.object;o.data.materials.append(crowd)
bm2=bmesh.new();bm2.from_mesh(o.data);[bm2.faces.remove(f) for f in list(bm2.faces) if len(f.verts)>4];bm2.to_mesh(o.data)
for m_ in o.data.polygons: m_.use_smooth=True
o.scale=(1,1,1);o.rotation_euler=(math.radians(-8),0,0)
# floodlights
for x in (-30,30):
    bpy.ops.object.light_add(type='AREA',location=(x,30,22));l=bpy.context.object;l.data.energy=40000;l.data.size=4;l.data.color=(1,0.95,0.85)
    l.rotation_euler=(Vector((0,6,0))-l.location).to_track_quat('-Z','Y').to_euler()
# world sky + sun
wd=bpy.data.worlds.new('w');sc.world=wd;wd.use_nodes=True;wn=wd.node_tree;sky=wn.nodes.new('ShaderNodeTexSky')
try: sky.sky_type='HOSEK_WILKIE'
except: pass
sky.sun_elevation=math.radians(8) if hasattr(sky,'sun_elevation') else 0
wn.links.new(sky.outputs[0],wn.nodes['Background'].inputs[0]);wn.nodes['Background'].inputs[1].default_value=1.0
bpy.ops.object.light_add(type='SUN',rotation=(math.radians(55),0,math.radians(-35)));L=bpy.context.object;L.rotation_euler=(math.radians(78),0,math.radians(150));L.data.energy=3.5;L.data.color=(1,0.78,0.55);L.data.angle=math.radians(2)
# camera low behind ball, DOF
bpy.ops.object.camera_add(location=(1.0,-2.6,0.55));cam=bpy.context.object;sc.camera=cam
d=Vector((0.0,9,1.2))-cam.location;cam.rotation_euler=d.to_track_quat('-Z','Y').to_euler();cam.data.lens=28
cam.data.dof.use_dof=True;cam.data.dof.focus_object=ball;cam.data.dof.aperture_fstop=2.0
r=sc.render;r.resolution_x=1080;r.resolution_y=1920;r.resolution_percentage=int(sys.argv[-1]) if sys.argv[-1].isdigit() else 100
sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast'
r.engine='CYCLES';sc.cycles.device='CPU';sc.cycles.samples=24;sc.cycles.use_denoising=True;sc.cycles.max_bounces=4
r.filepath='/home/claude/blend/test2.png'
t=time.time();bpy.ops.render.render(write_still=True);print('CYCLES',time.time()-t)
