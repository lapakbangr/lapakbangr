"""Contact sheet 4x3 (12 panel vertikal 360x640) zombie kentongan.
Kualitas dipertahankan dari close-up terakhir: tekstur prosedural pos ronda,
Shade Smooth, soft contact shadow, lighting hangat, AgX, AO, kabut, rim light.
TANPA subtitle, TANPA audio, BUKAN render video.
Render: blender -b --python buat_contact_sheet_12.py -- [preview|panel 1 2 ...]
"""
import bpy, math, os, sys, random
from mathutils import Vector as V
DIR=os.path.dirname(os.path.abspath(__file__)); ARGS=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
PREVIEW='preview' in ARGS
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
sc.render.engine='BLENDER_EEVEE'
sc.eevee.taa_render_samples=8 if PREVIEW else 12
sc.eevee.volumetric_samples=10
sc.eevee.use_shadows=True; sc.eevee.shadow_ray_count=2
sc.eevee.use_fast_gi=True; sc.eevee.fast_gi_method='AMBIENT_OCCLUSION_ONLY'
sc.eevee.fast_gi_quality=0.75; sc.eevee.fast_gi_distance=3
sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'
sc.view_settings.exposure=0.45
sc.render.resolution_x,sc.render.resolution_y=(180,320) if PREVIEW else (360,640)
sc.render.resolution_percentage=100

def srgb(h): return tuple((int(h[i:i+2],16)/255)**2.2 for i in (0,2,4))+(1,)
def mat(name,hexcol,rough=.55,kind=None,scale=6,contrast=.35,emit=0):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree
    bs=nt.nodes['Principled BSDF']; bs.inputs['Roughness'].default_value=rough
    base=srgb(hexcol)
    if emit:
        bs.inputs['Emission Color'].default_value=base; bs.inputs['Emission Strength'].default_value=emit
    if not kind:
        bs.inputs['Base Color'].default_value=base; return m
    tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping')
    mp.inputs['Scale'].default_value=(scale,scale,scale)
    nt.links.new(tc.outputs['Object'],mp.inputs['Vector'])
    if kind=='kayu':
        tex=nt.nodes.new('ShaderNodeTexWave'); tex.wave_type='BANDS'
        tex.inputs['Scale'].default_value=scale; tex.inputs['Distortion'].default_value=2.5
        tex.inputs['Detail'].default_value=4; out=tex.outputs['Color']
    elif kind=='genteng':
        tex=nt.nodes.new('ShaderNodeTexBrick')
        tex.inputs['Scale'].default_value=scale; tex.inputs['Mortar Size'].default_value=.035
        tex.inputs['Brick Width'].default_value=.55; tex.inputs['Row Height'].default_value=.28
        tex.offset=.5; out=tex.outputs['Color']
    elif kind=='aspal':
        tex=nt.nodes.new('ShaderNodeTexVoronoi'); tex.feature='F1'
        tex.inputs['Scale'].default_value=scale; out=tex.outputs['Distance']
    else:
        tex=nt.nodes.new('ShaderNodeTexNoise'); tex.inputs['Scale'].default_value=scale
        tex.inputs['Detail'].default_value=5; tex.inputs['Roughness'].default_value=.8
        out=tex.outputs['Fac']
    nt.links.new(mp.outputs['Vector'],tex.inputs['Vector'])
    ramp=nt.nodes.new('ShaderNodeValToRGB')
    dark=tuple(c*(1-contrast) for c in base[:3])+(1,); light=tuple(min(1,c*(1+contrast*.7)) for c in base[:3])+(1,)
    ramp.color_ramp.elements[0].color=dark; ramp.color_ramp.elements[1].color=light
    nt.links.new(out,ramp.inputs['Fac']); nt.links.new(ramp.outputs['Color'],bs.inputs['Base Color'])
    bump=nt.nodes.new('ShaderNodeBump'); bump.inputs['Strength'].default_value=.45 if kind in('aspal','genteng') else .25
    bump.inputs['Distance'].default_value=.06
    nt.links.new(out,bump.inputs['Height']); nt.links.new(bump.outputs['Normal'],bs.inputs['Normal'])
    return m

M=dict(
 aspal=mat('aspal','454e5e',.95,'aspal',11,.38), trotoar=mat('trotoar','8d929c',.9,'tembok',9,.3),
 kayu=mat('kayu','a06a3c',.75,'kayu',3,.55), kayu_gelap=mat('kayu-gelap','5d3b22',.8,'kayu',4,.4),
 kayu_baru=mat('kayu-baru','d9a45c',.55,'kayu',3,.45),
 genteng=mat('genteng','c2503e',.85,'genteng',3.2,.6), genteng_biru=mat('genteng-biru','3c5a78',.85,'genteng',5,.4),
 tembok=mat('tembok','e8dcc4',.9,'tembok',7,.22), tembok_teal=mat('tembok-teal','7fb5a8',.9,'tembok',7,.22),
 tembok_pink=mat('tembok-pink','d9a0a8',.9,'tembok',7,.22), tembok_kuning=mat('tembok-kuning','e6c98a',.9,'tembok',7,.22),
 pink=mat('baju-pink','ff6f96',.6,'tembok',14,.18), marun=mat('celana','74243f',.65,'tembok',14,.18),
 kulit=mat('kulit','ffc98a',.5,'tembok',18,.12), kulit2=mat('kulit2','e8a878',.5,'tembok',18,.12),
 rambut=mat('rambut','1c1414',.45,'tembok',16,.3), putih=mat('putih','f6f1ea',.5),
 hijau=mat('hijau','3e7d4e',.7,'tembok',10,.25), kuning=mat('kuning','f2c94c',.6),
 merah=mat('merah','c0392b',.6), biru=mat('biru','3a6ea8',.6), ungu=mat('ungu','8b3a6e',.65,'tembok',12,.2),
 daun=mat('daun','2e5d3a',.9,'tembok',8,.4), tanah=mat('tanah','4a5d3a',.95,'tembok',8,.4),
 kapur=mat('kapur','f4f2ea',.95,'tembok',16,.15), abu=mat('abu','9aa0a8',.8,'tembok',10,.3),
 hitam=mat('hitam','17110e',.6), coklat=mat('coklat','6b4226',.75,'kayu',4,.4),
 lampu=mat('lampu-hangat','ffd9a0',.3,emit=6), jendela=mat('jendela-nyala','ffca7a',.4,emit=3),
 mata_z=mat('mata-zombie','ffe45e',.3,emit=5),
)
def link(o,par=None):
    bpy.context.collection.objects.link(o)
    if par:o.parent=par
    return o
def box(name,c,s,m,par=None,bev=.045,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(location=c)
    o=bpy.context.object; o.name=name; o.dimensions=s; o.rotation_euler=rot
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    if m:o.data.materials.append(m)
    if bev:
        md=o.modifiers.new('bevel-halus','BEVEL'); md.width=min(bev,min(s)*.32); md.segments=3
    if par:o.parent=par
    return o
def cyl(name,c,r,h,m,par=None,rot=(0,0,0),verts=20):
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts,radius=r,depth=h,location=c)
    o=bpy.context.object; o.name=name; o.rotation_euler=rot
    if m:o.data.materials.append(m)
    for p in o.data.polygons:p.use_smooth=True
    md=o.modifiers.new('bevel-halus','BEVEL'); md.width=min(.03,r*.4); md.segments=2
    if par:o.parent=par
    return o
def sphere(name,c,r,m,par=None,scale=(1,1,1)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=c)
    o=bpy.context.object; o.name=name; o.scale=scale
    if m:o.data.materials.append(m)
    for p in o.data.polygons:p.use_smooth=True
    if par:o.parent=par
    return o
def shade_smooth_auto(o,angle=40):
    for ob in bpy.context.selected_objects: ob.select_set(False)
    o.select_set(True); bpy.context.view_layer.objects.active=o
    bpy.ops.object.shade_auto_smooth(use_auto_smooth=True,angle=math.radians(angle))
    return o
def empty(name,c=(0,0,0),par=None):
    o=link(bpy.data.objects.new(name,None),par); o.location=c; return o
def text_obj(txt,c,size,m,par=None,yaw=0):
    cu=bpy.data.curves.new(txt,'FONT'); cu.body=txt; cu.align_x='CENTER'; cu.align_y='CENTER'
    cu.size=size; cu.extrude=.03; cu.bevel_depth=.008
    o=link(bpy.data.objects.new('teks-'+txt,cu),par); o.location=c
    o.rotation_euler=(math.radians(90),0,yaw); cu.materials.append(m); return o
def hide(o,vis=True):
    for c in [o]+list(o.children_recursive): c.hide_render=not vis

# soft contact shadow material (gradasi radial transparan)
def shadow_mat():
    N=128; img=bpy.data.images.new('bayangan-lembut',N,N,alpha=True); px=[]
    for j in range(N):
        for i in range(N):
            dx=(i/(N-1))*2-1; dy=(j/(N-1))*2-1; r=math.sqrt(dx*dx+dy*dy)
            a=0.0 if r>=1 else .55*((1-r)**1.7)
            px.extend((.015,.02,.04,a))
    img.pixels=px; img.pack()
    m=bpy.data.materials.new('bayangan-kontak-lembut'); m.use_nodes=True
    bs=m.node_tree.nodes['Principled BSDF']; bs.inputs['Roughness'].default_value=1
    bs.inputs['Specular IOR Level'].default_value=0
    tex=m.node_tree.nodes.new('ShaderNodeTexImage'); tex.image=img
    m.node_tree.links.new(tex.outputs['Color'],bs.inputs['Base Color'])
    m.node_tree.links.new(tex.outputs['Alpha'],bs.inputs['Alpha'])
    try: m.surface_render_method='BLENDED'
    except Exception: pass
    m.use_transparent_shadow=True
    return m
SHADOW=shadow_mat()
def contact_shadow(par,w=1.95,d=1.35):
    bpy.ops.mesh.primitive_plane_add(size=1,location=(0,.05,.02))
    o=bpy.context.object; o.name='bayangan-kontak-lembut'; o.dimensions=(w,d,0)
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    o.data.materials.append(SHADOW); o.visible_shadow=False; o.visible_glossy=False; o.parent=par
    return o

# ---------- langit gradasi + bintang + kabut ----------
w=bpy.data.worlds.new('langit'); sc.world=w; w.use_nodes=True; nt=w.node_tree
bg=nt.nodes['Background']; tc=nt.nodes.new('ShaderNodeTexCoord')
sep=nt.nodes.new('ShaderNodeSeparateXYZ'); ramp=nt.nodes.new('ShaderNodeValToRGB')
ramp.color_ramp.elements[0].position=.02; ramp.color_ramp.elements[0].color=srgb('1d3a63')
ramp.color_ramp.elements[1].position=.18; ramp.color_ramp.elements[1].color=srgb('040918')
nt.links.new(tc.outputs['Normal'],sep.inputs['Vector']); nt.links.new(sep.outputs['Z'],ramp.inputs['Fac'])
nt.links.new(ramp.outputs['Color'],bg.inputs['Color']); bg.inputs['Strength'].default_value=.8
random.seed(3)
star_m=mat('bintang','ffffff',.3,emit=2); STARS=empty('bintang')
for i in range(110):
    sphere('bintang',(random.uniform(-22,22),30,random.uniform(7,19)),random.uniform(.04,.09),star_m,STARS)
fog_m=bpy.data.materials.new('kabut'); fog_m.use_nodes=True; fnt=fog_m.node_tree
fnt.nodes.remove(fnt.nodes['Principled BSDF'])
vol=fnt.nodes.new('ShaderNodeVolumePrincipled')
vol.inputs['Color'].default_value=srgb('7d9cc4'); vol.inputs['Density'].default_value=.0035
fnt.links.new(vol.outputs['Volume'],fnt.nodes['Material Output'].inputs['Volume'])
fog=box('kabut-kedalaman',(0,16.5,4.5),(44,11,10),fog_m,bev=.01); fog.modifiers.clear()

# ---------- set kampung ----------
box('tanah',(0,6,-.14),(46,42,.12),M['tanah'],bev=.02)
box('aspal-jalan',(0,3,-.05),(11,34,.12),M['aspal'],bev=.02)
box('trotoar-kiri',(-6.2,3,.05),(1.6,34,.14),M['trotoar'],bev=.03)
box('trotoar-kanan',(6.2,3,.05),(1.6,34,.14),M['trotoar'],bev=.03)
for i,y in enumerate(range(-11,18,2)):
    box('kanstin-kiri',(-5.35,y,.08),(.22,.95,.18),M['putih'] if i%2 else M['rambut'],bev=.03)
    box('kanstin-kanan',(5.35,y,.08),(.22,.95,.18),M['rambut'] if i%2 else M['putih'],bev=.03)
for y in (-6,-1,8,13): box('marka-jalan',(0,y,.02),(.22,1.9,.03),M['putih'],bev=.01)
# garis kapur melintang jalan (panel 4)
KAPUR=empty('garis-kapur',(0,2.2,0))
for i in range(14):
    box('kapur',(-4.9+i*.75,random.uniform(-.06,.06),.035),(.68,.30,.05),M['kapur'],KAPUR,.02,(0,0,random.uniform(-.06,.06)))

def house(x,y,wm,rm,h=5.0,wd=4.8,yaw=0):
    g=empty('rumah',(x,y,0)); g.rotation_euler.z=yaw
    box('badan-rumah',(0,0,h/2),(wd,3.6,h),wm,g,.08)
    for s in(-1,1): box('atap-rumah',(0,s*1.0,h+.72),(wd+.9,2.7,.22),rm,g,.05,(s*math.radians(26),0,0))
    box('bubungan-rumah',(0,0,h+1.32),(wd+.95,.38,.28),M['kayu_gelap'],g,.05)
    box('pintu',(0,-1.83,1.25),(1.05,.1,2.5),M['kayu_gelap'],g,.04)
    box('jendela-nyala',(-wd/4,-1.84,h*.58),(.95,.08,1.15),M['jendela'],g,.03)
    box('jendela-nyala2',(wd/4,-1.84,h*.58),(.95,.08,1.15),M['jendela'],g,.03)
    box('teras',(0,-2.25,.16),(wd*.8,1.0,.32),M['trotoar'],g,.04)
    return g
# rumah latar + sisi (gang di kiri antara rumah x=-10.5)
house(-9.8,10.5,M['tembok_pink'],M['genteng_biru'],4.8)
house(9.8,10.5,M['tembok'],M['genteng'],5.1)
house(-3.5,15.5,M['tembok_kuning'],M['genteng_biru'],5.4)
house(10.5,15.5,M['tembok_teal'],M['genteng'],5.2)
house(-12.8,-11.5,M['tembok'],M['genteng'],4.7)
house(10.8,-3.0,M['tembok_pink'],M['genteng_biru'],4.9)
house(-12.9,-4.2,M['tembok_teal'],M['genteng'],5.0)   # dinding gang kiri
house(-5.9,-4.2,M['tembok_kuning'],M['genteng_biru'],4.6)  # dinding gang kanan (celah gang x~-9.4)
def tree(x,y,s=1.0,kamboja=False):
    g=empty('pohon',(x,y,0))
    cyl('batang',(0,0,1.5*s),.24*s,3.0*s,M['kayu_gelap'],g)
    if kamboja:
        for dx,dy,dz in [(-1.1,0,3.4),(0,.3,3.9),(1.1,-.2,3.5),(-.5,-.4,3.1),(.6,.4,3.2)]:
            cyl('cabang',(dx*.5,dy*.5,dz-.5),.11*s,1.6*s,M['kayu_gelap'],g,(dy*.5,-dx*.45,0))
            sphere('tajuk-kamboja',(dx,dy,dz),.78*s,M['daun'],g,(1,1,.75))
            for k in range(7):
                sphere('bunga-kamboja',(dx+random.uniform(-.65,.65),dy+random.uniform(-.5,.2),dz+random.uniform(-.25,.55)),.13*s,M['putih'],g)
    else:
        for dx,dy,dz,r in [(0,0,3.7,1.7),(-.85,.2,3.05,1.2),(.85,-.1,3.15,1.25)]:
            sphere('tajuk',(dx*s,dy*s,dz*s),r*s,M['daun'],g,(1,1,.82))
    return g
for x,y in [(-13.5,-8),(7.9,-6),(-8.2,12.5),(12.5,6),(-13,8)]: tree(x,y,1.05)
tree(6.6,17.6,1.25,kamboja=True)  # pohon kamboja gerbang belakang

# ---------- pos ronda (tekstur sama close-up) ----------
PR=empty('pos-ronda',(3.4,6.2,0))
box('lantai-pos',(0,0,.28),(5.2,3.6,.56),M['kayu'],PR,.06)
for sx in(-1,1):
    for sy in(-1,1): box('tiang-pos',(sx*2.3,sy*1.5,2.5),(.34,.34,4.4),M['kayu_gelap'],PR,.05)
box('dinding-belakang',(0,1.62,2.2),(5.0,.22,3.6),M['tembok'],PR,.05)
for sx in(-1,1): box('dinding-samping',(sx*2.42,.6,1.6),(.2,2.2,2.4),M['tembok_teal'],PR,.05)
box('bangku-slat',(0,-.2,.95),(4.2,.9,.16),M['kayu'],PR,.04)
box('bangku-kaki-kiri',(-1.9,-.2,.68),(.25,.9,.5),M['kayu_gelap'],PR,.04)
box('bangku-kaki-kanan',(1.9,-.2,.68),(.25,.9,.5),M['kayu_gelap'],PR,.04)
for s in(-1,1): box('atap-pos',(0,s*1.05,5.55),(6.0,2.9,.22),M['genteng'],PR,.05,(s*math.radians(24),0,0))
box('bubungan-pos',(0,0,6.28),(6.1,.4,.3),M['kayu_gelap'],PR,.06)
box('lisplang-pos',(0,-2.28,4.92),(6.05,.16,.34),M['kayu_gelap'],PR,.04)
for i in range(13): box('alur-genteng',(-2.7+i*.45,-1.28,5.62),(.13,2.5,.1),M['merah'],PR,.03,(math.radians(-24),0,0))
box('papan-pos',(-.35,-1.86,4.35),(2.7,.14,.72),M['putih'],PR,.04)
text_obj('POS RONDA',(3.05,4.24,4.35),.46,M['rambut'])
box('jadwal-ronda',(-1.15,1.45,3.1),(1.5,.1,1.1),M['putih'],PR,.03)
text_obj('JADWAL',(2.25,7.6,3.35),.34,M['biru']); text_obj('RONDA',(2.25,7.6,2.85),.34,M['biru'])
cyl('kap-lampu-pos',(0,-.6,4.55),.34,.3,M['hijau'],PR)
sphere('bohlam-pos',(3.4,5.6,4.32),.19,M['lampu'])
# kentongan gantung lama + kentongan BARU (panel 12)
KENTO_GANTUNG=empty('kentongan-gantung',(4.95,5.05,0))
cyl('kentongan-lama',(0,0,3.1),.30,1.5,M['kayu'],KENTO_GANTUNG)
cyl('tali-kentongan',(0,0,4.25),.035,.85,M['rambut'],KENTO_GANTUNG)
cyl('pemukul-gantung',(.42,-.18,2.9),.06,1.0,M['kayu_gelap'],KENTO_GANTUNG,(math.radians(18),0,math.radians(-14)))
KENTO_BARU=empty('kentongan-baru',(4.95,5.05,0))
cyl('kentongan-baru-badan',(0,0,3.1),.32,1.55,M['kayu_baru'],KENTO_BARU)
cyl('tali-baru',(0,0,4.28),.035,.8,M['merah'],KENTO_BARU)
cyl('pita-baru',(0,0,3.72),.35,.22,M['merah'],KENTO_BARU)
cyl('pemukul-baru',(.44,-.18,2.9),.06,1.0,M['kayu_baru'],KENTO_BARU,(math.radians(18),0,math.radians(-14)))

# ---------- warung Bu Febby + warteg + nasi padang ----------
WR=empty('warung-bu-febby',(-6.6,6.8,0))
box('badan-warung',(0,.7,1.95),(5.0,2.8,3.9),M['tembok_teal'],WR,.07)
box('atap-warung',(0,.3,4.45),(5.9,3.9,.24),M['genteng'],WR,.05,(math.radians(10),0,0))
box('meja-warung',(0,-1.25,1.05),(4.6,.95,1.1),M['kayu'],WR,.05)
box('papan-warung',(0,-1.45,3.65),(4.3,.14,.7),M['kuning'],WR,.04)
text_obj('WARUNG BU FEBBY',(-6.6,5.24,3.65),.44,M['merah'])
TOPLES_BUKA=None
for i in range(6):
    cyl('toples-kerupuk',(-1.75+i*.7,-1.25,1.95),.26,.66,M['putih'],WR)
    lid=cyl('tutup-toples',(-1.75+i*.7,-1.25,2.33),.28,.1,M['merah'],WR)
    if i==2: TOPLES_BUKA=lid
for i in range(10): box('sachet',(-1.95+i*.43,-.82,3.0),(.32,.06,.44),[M['merah'],M['kuning'],M['biru'],M['hijau']][i%4],WR,.02)
for r in range(2):
    for i in range(7): box('rak-barang',(-1.9+i*.63,-.55,2.15+r*.55),(.48,.3,.42),[M['merah'],M['kuning'],M['biru'],M['hijau'],M['ungu']][(i+r)%5],WR,.03)
sphere('bohlam-warung',(-6.6,5.35,3.05),.17,M['lampu'])
def stall(x,y,label,sign_m,text_m,roof_m):
    g=empty(label,(x,y,0))
    box('badan-kios',(0,.6,1.8),(4.4,2.5,3.6),M['tembok'],g,.07)
    box('atap-kios',(0,.25,4.0),(5.2,3.4,.22),roof_m,g,.05,(math.radians(12),0,0))
    box('etalase',(0,-1.0,1.55),(3.6,.7,1.5),M['putih'],g,.04)
    box('meja-kios',(0,-1.35,.75),(4.0,.8,.9),M['kayu'],g,.05)
    box('papan-kios',(0,-1.3,3.35),(3.8,.14,.66),sign_m,g,.04)
    text_obj(label,(x,y-1.42,3.35),.5,text_m)
    for i in range(5): box('lauk',(-1.4+i*.7,-1.35,1.35),(.55,.5,.35),[M['merah'],M['kuning'],M['hijau'],M['coklat']][i%4],g,.04)
    sphere('bohlam-kios',(x,y-1.5,2.85),.15,M['lampu'])
    return g
stall(-7.0,0.2,'WARTEG',M['kuning'],M['biru'],M['genteng_biru'])
stall(7.4,0.6,'NASI PADANG',M['merah'],M['kuning'],M['genteng'])
# gerobak sayur pinggir jalan
GR=empty('gerobak-sayur',(-5.5,-8.4,0)); GR.rotation_euler.z=math.radians(18)
box('bak-gerobak',(0,0,1.05),(2.2,1.3,.75),M['kayu'],GR,.05)
for sx in(-1,1): cyl('roda-gerobak',(sx*1.0,0,.48),.48,.14,M['rambut'],GR,(0,math.radians(90),0))
cyl('tiang-payung',(0,0,2.1),.06,1.8,M['kayu_gelap'],GR)
bpy.ops.mesh.primitive_cone_add(vertices=18,radius1=1.65,radius2=.12,depth=.55,location=(0,0,3.15))
pay=bpy.context.object; pay.name='payung-gerobak'; pay.parent=GR; pay.data.materials.append(M['merah'])
for i in range(8): sphere('sayur',(random.uniform(-.9,.9),random.uniform(-.45,.45),1.55),.24,[M['hijau'],M['kuning'],M['merah']][i%3],GR)
# lampu jalan
LAMPU_JALAN=[]
for x,y in [(-5.2,-7),(5.2,-2.5),(-5.2,9.5),(5.2,12)]:
    cyl('tiang-lampu',(x,y,2.4),.11,4.8,M['kayu_gelap'])
    box('lengan-lampu',(x+(0.55 if x<0 else -0.55),y,4.75),(1.2,.12,.12),M['kayu_gelap'],bev=.03)
    sphere('bohlam-jalan',(x+(1.05 if x<0 else -1.05),y,4.55),.2,M['lampu'])
    LAMPU_JALAN.append((x+(1.05 if x<0 else -1.05),y,4.5))
# gerbang belakang + kuburan
GT=empty('gerbang-belakang',(3.2,17.8,0))
for sx in(-1,1):
    box('tiang-gerbang',(sx*2.6,0,2.2),(1.0,1.0,4.4),M['tembok_kuning'],GT,.07)
    box('atap-tiang-gerbang',(sx*2.6,0,4.65),(1.5,1.5,.5),M['genteng'],GT,.05)
box('palang-gerbang',(0,0,5.15),(6.6,.9,.75),M['kayu_gelap'],GT,.06)
box('papan-gerbang',(0,-.52,5.15),(3.6,.12,.62),M['putih'],GT,.04)
text_obj('KAMPUNG KITA',(3.2,17.2,5.15),.44,M['rambut'])
for sx in(-1,1):
    box('pintu-gerbang',(sx*1.55,.25,1.35),(2.0,.12,2.7),M['kayu'],GT,.04,(0,0,sx*math.radians(14)))
for i,(x,y) in enumerate([(-1,20.5),(1.5,21.5),(4,20.8),(6.5,21.8),(-3,22)]):
    sphere('gundukan-kubur',(x,y,.15),1.05,M['tanah'],scale=(1.25,.8,.42))
    box('nisan',(x,y+.55,.75),(.42,.14,1.1),M['abu'],bev=.06)
    sphere('bunga-tabur',(x+.4,y-.3,.42),.16,M['putih'])
# gang jemuran (celah x~-9.3, y 0..6)
JEMUR=empty('jemuran-gang',(0,0,0))
for y,z in [(-6.6,4.35),(-4.8,4.6),(-3.0,4.35)]:
    cyl('tali-jemuran',(-9.3,y,z),.025,3.6,M['putih'],JEMUR,(0,math.radians(90),0))
    for i,cm in enumerate([M['merah'],M['biru'],M['kuning'],M['hijau'],M['ungu']]):
        box('baju-jemuran',(-10.5+i*.62,y,z-.42),(.52,.06,.8),cm,JEMUR,.02,(math.radians(random.uniform(-5,5)),0,0))
box('lantai-gang',(-9.4,-4.8,.02),(3.4,8.5,.06),M['trotoar'],bev=.02)

# ---------- karakter blocky upgrade (Shade Smooth, soft shadow, lengan rapat) ----------
FACE_MATS={}
for nm in ('panik','kaget','senyum','bingung'):
    fm=bpy.data.materials.new('wajah-'+nm); fm.use_nodes=True
    bs=fm.node_tree.nodes['Principled BSDF']; bs.inputs['Roughness'].default_value=.45
    tex=fm.node_tree.nodes.new('ShaderNodeTexImage'); tex.image=bpy.data.images.load(os.path.join(DIR,f'wajah-{nm}.png'))
    fm.node_tree.links.new(tex.outputs['Color'],bs.inputs['Base Color'])
    fm.node_tree.links.new(tex.outputs['Alpha'],bs.inputs['Alpha'])
    try: fm.surface_render_method='BLENDED'
    except Exception: pass
    FACE_MATS[nm]=fm

def person(name,skin_m,shirt_m,pants_m,hair='biasa',hair_m=None,skirt_m=None,glow=False,mustache=False,beard=False,syauqi=False):
    hair_m=hair_m or M['rambut']
    root=empty(name); p={'root':root,'name':name}
    contact_shadow(root)
    for s,key in ((-1,'legL'),(1,'legR')):
        hip=empty(key,(s*.24,0,.86),root)
        box('kaki',(0,0,-.40),(.42,.44,.82),pants_m,hip,.09)
        shoe=box('sepatu',(0,-.10,-.77),(.46,.72,.18),M['putih'] if syauqi else M['rambut'],hip,.06)
        foot=box('kaki-telanjang',(0,-.10,-.80),(.40,.62,.13),skin_m,hip,.05); hide(foot,False)
        p[key]=hip; p[key+'_shoe']=shoe; p[key+'_foot']=foot
    if skirt_m: box('sarung-bawah',(0,0,.62),(1.06,.66,.95),skirt_m,root,.08)
    badan=box('badan',(0,0,1.38),(.98,.54,1.08),shirt_m,root,.1); shade_smooth_auto(badan)
    if syauqi:
        box('kerah',(0,-.26,1.86),(.6,.08,.22),M['putih'],root,.03)
        cyl('sarung-leher',(0,0,1.98),.36,.3,M['hijau'],root)
        box('ujung-sarung',(.28,-.3,1.55),(.3,.07,.75),M['hijau'],root,.04)
    for s,key in ((-1,'armL'),(1,'armR')):
        piv=empty(key,(s*.47,0,1.82),root)  # pangkal ditanam ke bahu
        bahu=box('pangkal-bahu',(s*.01,0,-.03),(.38,.38,.38),shirt_m,piv,.12); shade_smooth_auto(bahu)
        lengan=box('lengan',(s*.07,0,-.38),(.34,.36,.82),shirt_m,piv,.09); shade_smooth_auto(lengan)
        tangan=box('tangan',(s*.10,0,-.88),(.32,.34,.34),skin_m,piv,.09); shade_smooth_auto(tangan)
        p[key]=piv
    head=empty('kepala-pivot',(0,0,2.02),root); p['head']=head
    kepala=box('kepala',(0,0,.46),(.92,.78,.92),skin_m,head,.2); shade_smooth_auto(kepala)
    if syauqi:
        box('rambut-atas',(0,.05,.95),(1.0,.86,.26),M['rambut'],head,.1)
        box('rambut-belakang',(0,.36,.5),(.98,.18,.8),M['rambut'],head,.08)
        for s in(-1,1): box('rambut-samping',(s*.47,.12,.55),(.12,.5,.6),M['rambut'],head,.04)
        random.seed(7)
        for i in range(5):
            for j in range(4):
                x=-.4+i*.2+random.uniform(-.04,.04); y=-.22+j*.19+random.uniform(-.04,.04)
                bpy.ops.mesh.primitive_cone_add(vertices=7,radius1=.10,radius2=0,depth=.34,
                    location=(x,y,1.14),rotation=(random.uniform(-.2,.2),x*.45,0))
                o=bpy.context.object; o.parent=head; o.data.materials.append(M['rambut'])
        # poni dirapikan sedikit: pita dasar + helai pendek berjarak, bersih di atas kacamata
        pp=box('poni-dasar-putih',(-.235,-.43,.945),(.47,.09,.12),M['putih'],head,.04); shade_smooth_auto(pp)
        ph=box('poni-dasar-hitam',(.235,-.43,.945),(.47,.09,.12),M['rambut'],head,.04); shade_smooth_auto(ph)
        for x in (-.36,-.24,-.12,0,.12,.24,.36):
            bpy.ops.mesh.primitive_cone_add(vertices=12,radius1=.05,radius2=0,depth=.26,
                location=(x,-.45,.875),rotation=(math.radians(180),0,0))
            o=bpy.context.object; o.name='helai-poni'; o.parent=head
            o.data.materials.append(M['putih'] if x<0 else M['rambut'])
            for pol in o.data.polygons: pol.use_smooth=True
        bpy.ops.mesh.primitive_plane_add(size=.86,location=(0,-.405,.44),rotation=(math.radians(90),0,0))
        fo=bpy.context.object; fo.name='wajah-2d'; fo.parent=head; fo.data.materials.append(FACE_MATS['panik'])
        p['face']=fo
    else:
        F=-.405
        eye_m=M['mata_z'] if glow else M['hitam']
        for s in(-1,1):
            box('mata',(s*.21,F,.52),(.15,.04,.19),eye_m,head,.02)
            box('alis',(s*.21,F-.01,.72),(.24,.04,.06),M['hitam'],head,.015,(0,0,s*math.radians(10 if glow else -6)))
        box('hidung',(0,F-.02,.36),(.1,.06,.14),skin_m,head,.03)
        box('mulut',(0,F,.16),(.28,.04,.07),M['hitam'],head,.02)
        if mustache: box('kumis',(0,F-.015,.27),(.46,.05,.11),M['rambut'],head,.03)
        if beard: box('jenggot',(0,-.34,.02),(.62,.16,.42),M['putih'],head,.07)
        if hair=='peci':
            box('peci',(0,.02,.98),(.86,.76,.30),M['hitam'],head,.07)
        elif hair=='hijab':
            box('hijab',(0,.08,.55),(1.06,.9,1.05),hair_m,head,.16)
            box('hijab-depan',(0,-.30,.02),(1.0,.34,.62),hair_m,head,.09)
            # buka muka lagi di depan hijab
            box('muka-hijab',(0,-.30,.48),(.78,.30,.78),skin_m,head,.14)
            for s in(-1,1):
                box('mata-hijab',(s*.19,-.465,.55),(.13,.04,.17),M['hitam'],head,.02)
                box('alis-hijab',(s*.19,-.47,.74),(.22,.04,.05),M['hitam'],head,.015)
            box('mulut-hijab',(0,-.465,.22),(.24,.04,.06),M['hitam'],head,.02)
        elif hair=='zombie':
            box('rambut-zombie',(0,.04,.96),(.98,.84,.24),hair_m,head,.08)
            random.seed(hash(name)%999)
            for i in range(7):
                bpy.ops.mesh.primitive_cone_add(vertices=6,radius1=.1,radius2=0,depth=.36,
                    location=(random.uniform(-.4,.4),random.uniform(-.3,.35),1.16),
                    rotation=(random.uniform(-.4,.4),random.uniform(-.4,.4),0))
                o=bpy.context.object; o.parent=head; o.data.materials.append(hair_m)
        elif hair=='tua':
            box('rambut-tua',(0,.10,.94),(.96,.8,.24),M['putih'],head,.09)
            for s in(-1,1): box('rambut-tua-samping',(s*.47,.1,.55),(.12,.5,.62),M['putih'],head,.04)
        else:
            box('rambut-biasa',(0,.05,.95),(.98,.84,.26),hair_m,head,.09)
            box('rambut-belakang',(0,.37,.52),(.96,.16,.78),hair_m,head,.07)
    return p

def skin_mat(hexc): return mat('kulit-'+hexc,hexc,.5,'tembok',18,.12)
def cloth_mat(hexc): return mat('kain-'+hexc,hexc,.62,'tembok',13,.2)
SY=person('Syauqi',M['kulit'],M['pink'],M['marun'],syauqi=True)
RT=person('PakRT',M['kulit2'],cloth_mat('2e7d4f'),M['coklat'],hair='peci',skirt_m=cloth_mat('7a4a2b'),mustache=True)
RT['root'].scale=(1.07,1.07,1.07)
FB=person('BuFebby',skin_mat('f0b890'),M['ungu'],cloth_mat('4a2c5a'),hair='hijab',hair_m=mat('hijab-teal','2a9d8f',.65,'tembok',12,.2),skirt_m=cloth_mat('4a2c5a'))
FB['root'].scale=(1.03,1.03,1.03)
# senter Pak RT di tangan kanan
cyl('senter',(0.10,-.18,-.95),.09,.34,M['merah'],RT['armR'],(math.radians(90),0,0))
cyl('lensa-senter',(0.10,-.38,-.95),.11,.06,M['lampu'],RT['armR'],(math.radians(90),0,0))
ZOMBIES=[]
zskin=['5a8f3e','6fae4a','4e7d38','7ab648','5a8f3e','688f42']
zshirt=['4a4a55','5a3a3a','3a4a5a','55503a','40384a','4a5548']
for i in range(6):
    z=person(f'Zombie{i+1}',skin_mat(zskin[i]),cloth_mat(zshirt[i]),cloth_mat('33302e'),hair='zombie',hair_m=mat('rambut-z'+str(i),'22301c',.6,'tembok',12,.3),glow=True)
    z['root'].scale=(1.05,1.05,1.05); ZOMBIES.append(z)
ZTUA=person('ZombieTua',skin_mat('7d9b62'),cloth_mat('5a4a3a'),cloth_mat('33302e'),hair='tua',glow=True,beard=True)
ZTUA['root'].scale=(1.02,1.02,1.02)
WARGA=[]
for i,(sk,sh,pa,hair,hm) in enumerate([('e8a878','3a6ea8','2b3a55','biasa',None),('ffc98a','f2c94c','5a3a2b','hijab','c0392b'),
                                       ('d99a68','e67e22','33302e','peci',None),('f0b890','2a9d8f','4a2c5a','hijab','7b4a9e')]):
    wperson=person(f'Warga{i+1}',skin_mat(sk),cloth_mat(sh),cloth_mat(pa),hair=hair,
                   hair_m=cloth_mat(hm) if hm else None,skirt_m=cloth_mat(pa) if hair=='hijab' else None)
    wperson['root'].scale=(1.0+i*.02,)*3; WARGA.append(wperson)
ALLCH=[SY,RT,FB,ZTUA]+ZOMBIES+WARGA

# ---------- properti cerita ----------
# kentongan dipegang Syauqi (tongkat nempel tangan kanan)
KENTO_HELD=empty('kentongan-dipegang')
cyl('kentongan-held-badan',(0,0,0),.24,1.25,M['kayu'],KENTO_HELD)
cyl('kentongan-held-bibir',(0,0,.58),.27,.14,M['kayu_gelap'],KENTO_HELD)
box('celah-kentongan',(0,-.22,.05),(.09,.08,.8),M['hitam'],KENTO_HELD,.02)
cyl('tongkat-pemukul',(.38,-.30,.62),.055,1.05,M['kayu_gelap'],KENTO_HELD,(math.radians(38),0,math.radians(-32)))
sphere('tanda-bunyi',(-.42,-.25,.75),.11,M['kuning'],KENTO_HELD)
sphere('tanda-bunyi2',(.05,-.45,.95),.09,M['kuning'],KENTO_HELD)
# kentongan retak + kaleng kerupuk kosong (panel 5)
RETAK=empty('kentongan-retak-kaleng')
cyl('kentongan-retak-badan',(0,0,.78),.34,1.55,M['kayu_baru'],RETAK,(math.radians(7),0,math.radians(-5)))
for i,(dx,dz,rz) in enumerate([(-.1,1.25,.5),(.06,.95,-.6),(-.05,.62,.45),(.1,.35,-.4)]):
    box('retakan',(dx,-.36,dz),(.17,.08,.48),M['hitam'],RETAK,.01,(0,0,rz))
    box('serpih-retak',(dx+.13,-.34,dz),(.05,.06,.4),M['kayu_baru'],RETAK,.01,(0,0,rz))
cyl('kaleng-kerupuk',(1.15,-.15,.55),.52,1.1,M['merah'],RETAK)
cyl('kaleng-kosong-dalam',(1.15,-.15,1.11),.44,.05,M['hitam'],RETAK)
cyl('tutup-kaleng',(1.95,-.55,.07),.5,.09,M['abu'],RETAK,(math.radians(8),0,0))
box('label-kaleng',(1.15,-.68,.58),(.78,.05,.5),M['putih'],RETAK,.02)
text_obj('KERUPUK',(0,0,0),.3,M['merah'],RETAK).location=(1.15,-.72,.58)
for i in range(5): sphere('remah-kerupuk',(random.uniform(-.6,1.6),random.uniform(-1.1,-.6),.07),.09,M['kuning'],RETAK)
# sandal dipegang Bu Febby (panel 11)
SANDAL=empty('sandal-hilang')
box('alas-sandal',(0,0,0),(.42,.95,.13),M['merah'],SANDAL,.05)
box('tali-sandal',(0,-.18,.14),(.36,.16,.1),M['kuning'],SANDAL,.04)
box('tali-sandal2',(0,.22,.14),(.36,.16,.1),M['kuning'],SANDAL,.04)
# celana Pak RT di kepala zombie (panel 9)
CELANA=empty('celana-di-kepala')
celana_m=cloth_mat('c98a4b')  # coklat terang biar kebaca di gang gelap
box('pinggang-celana',(0,0,.18),(1.0,.85,.44),celana_m,CELANA,.08)
box('ikat-pinggang-celana',(0,-.44,.30),(.9,.06,.14),M['kuning'],CELANA,.02)
for s in(-1,1): cyl('kaki-celana',(s*.63,-.28,-.55),.21,1.25,celana_m,CELANA,(math.radians(10),0,s*math.radians(13)))

# ---------- cahaya ----------
def light(name,typ,c,energy,color,size=None,rot=None):
    ld=bpy.data.lights.new(name,typ); ld.energy=energy; ld.color=srgb(color)[:3]
    if size: ld.shape='RECTANGLE'; ld.size=size[0]; ld.size_y=size[1]
    o=link(bpy.data.objects.new(name,ld)); o.location=c
    if rot:o.rotation_euler=rot
    return o
SUN=light('bulan-matahari','SUN',(0,0,12),1.35,'8fb4e8',rot=(math.radians(52),0,math.radians(-35)))
KEY=light('kunci-wajah','AREA',(-5,-7,5),680,'ffd9b0',(5,5),rot=(math.radians(72),0,math.radians(-28)))
SP_POS=light('kolam-pos-ronda','SPOT',(3.4,5.6,4.3),700,'ffb85c')
SP_POS.data.spot_size=math.radians(105); SP_POS.data.spot_blend=.65; SP_POS.rotation_euler=(math.radians(18),0,0)
light('hangat-pos','POINT',(3.4,4.8,3.4),180,'ffb85c')
SP_WR=light('kolam-warung','SPOT',(-6.6,5.35,3.05),560,'ffb85c')
SP_WR.data.spot_size=math.radians(110); SP_WR.data.spot_blend=.7; SP_WR.rotation_euler=(math.radians(22),0,0)
for i,(x,y,z) in enumerate(LAMPU_JALAN): light(f'lampu-jalan-{i}','POINT',(x,y,z),120,'ffb85c')
light('lampu-gang','POINT',(-9.4,-7.4,3.6),520,'ffb85c')
sphere('bohlam-gang',(-9.4,-7.4,3.6),.15,M['lampu'])
RIM=light('rim-light','AREA',(0,4,4.6),850,'bfe0ff',(3.4,3.4),rot=(math.radians(96),0,math.radians(180)))
def set_mode(mode):
    if mode=='SUBUH':
        ramp.color_ramp.elements[0].color=srgb('cfe4f2'); ramp.color_ramp.elements[1].color=srgb('6fa8d8')
        bg.inputs['Strength'].default_value=1.0; sc.view_settings.exposure=.08
        ramp.color_ramp.elements[0].position=-.02; ramp.color_ramp.elements[1].position=.02
        SUN.data.energy=2.6; SUN.data.color=srgb('ffd9ae')[:3]
        SUN.rotation_euler=(math.radians(58),0,math.radians(38))
        vol.inputs['Density'].default_value=.0018; vol.inputs['Color'].default_value=srgb('c4d8ea')
        SP_POS.data.energy=220; SP_WR.data.energy=200; hide(STARS,False)
        RIM.data.energy=500; RIM.data.color=srgb('ffe2b8')[:3]
    else:
        ramp.color_ramp.elements[0].color=srgb('1d3a63'); ramp.color_ramp.elements[1].color=srgb('040918')
        bg.inputs['Strength'].default_value=.8; sc.view_settings.exposure=.45
        ramp.color_ramp.elements[1].position=.18
        SUN.data.energy=1.35; SUN.data.color=srgb('8fb4e8')[:3]
        SUN.rotation_euler=(math.radians(52),0,math.radians(-35))
        vol.inputs['Density'].default_value=.0035; vol.inputs['Color'].default_value=srgb('7d9cc4')
        SP_POS.data.energy=700; SP_WR.data.energy=980; hide(STARS,True)
        RIM.data.energy=850; RIM.data.color=srgb('bfe0ff')[:3]

# ---------- pose / penempatan ----------
def yaw_to(d): return math.atan2(d[0],-d[1])
def place(p,pos,face,armL=(0,0),armR=(0,0),head=(0,0,0),legL=0,legR=0,lean=0):
    r=p['root']; r.location=pos; r.rotation_euler=(lean,0,yaw_to(face))
    p['armL'].rotation_euler=(armL[0],0,armL[1]); p['armR'].rotation_euler=(armR[0],0,armR[1])
    p['head'].rotation_euler=head
    p['legL'].rotation_euler=(legL,0,0); p['legR'].rotation_euler=(legR,0,0)
    hide(r,True)
POSE={
 'idle':dict(armL=(-.12,.10),armR=(-.12,-.10)),
 'panik':dict(armL=(-2.55,.55),armR=(-2.55,-.55),legL=.18,legR=-.18),
 'zombie':dict(armL=(-1.35,.18),armR=(-1.35,-.18),head=(.08,0,.14),legL=.32,legR=-.32,lean=.10),
 'garuk':dict(armL=(-1.3,.18),armR=(-2.75,-.62),head=(.05,0,-.22),legL=.2,legR=-.2,lean=.08),
 'perut':dict(armL=(-.95,.42),armR=(-.95,-.42),head=(.28,0,.1),lean=.16),
 'tunjuk':dict(armL=(.2,.12),armR=(-1.5,-.08)),
 'lambai':dict(armL=(-.15,.12),armR=(-2.95,-.45),head=(0,0,-.08)),
 'bengong':dict(armL=(-.35,.3),armR=(-.35,-.3),head=(0,0,.16)),
 'lari':dict(armL=(-.9,.15),armR=(.75,-.15),legL=.8,legR=-.8,lean=.16),
}
def pose(p,pos,face,kind,**kw):
    d=dict(POSE[kind]); d.update(kw); place(p,pos,face,**d)
def reset_all():
    for p in ALLCH: hide(p['root'],False)
    for o in (KENTO_HELD,RETAK,SANDAL,CELANA,KENTO_BARU): hide(o,False)
    hide(KENTO_GANTUNG,True); hide(KAPUR,True)
    hide(SY['legL_shoe'],True); hide(SY['legL_foot'],False)
    SY['face'].data.materials[0]=FACE_MATS['panik']
    TOPLES_BUKA.rotation_euler=(0,0,0); TOPLES_BUKA.location=(-0.35,-1.25,2.33)
def sy_face(nm): SY['face'].data.materials[0]=FACE_MATS[nm]
def held_kentongan(sy_pos,face,z=1.62):
    d=V((face[0],face[1],0)).normalized(); side=V((-d.y,d.x,0))
    pos=V(sy_pos)+d*.72+side*.30; pos.z=z
    KENTO_HELD.location=pos; KENTO_HELD.rotation_euler=(math.radians(6),0,yaw_to(face))
    hide(KENTO_HELD,True); hide(KENTO_GANTUNG,False)  # kentongan gantung disembunyikan
cam_d=bpy.data.cameras.new('kamera'); cam_d.lens=36; cam_d.clip_end=300
cam_d.dof.use_dof=True; cam_d.dof.aperture_fstop=3.2  # depth of field tipis
cam=link(bpy.data.objects.new('kamera',cam_d)); sc.camera=cam
FOCUS=empty('titik-fokus')
cam_d.dof.focus_object=FOCUS
def camera(pos,target,lens=36,fstop=3.2):
    cam.location=pos; FOCUS.location=target
    cam.rotation_euler=(V(target)-V(pos)).to_track_quat('-Z','Y').to_euler()
    cam_d.lens=lens; cam_d.dof.aperture_fstop=fstop
    back=(V(pos)-V(target)); back.z=0; back.normalize()
    KEY.location=V(pos)+back*2.0+V((-1.2,0,2.2))  # dekat kamera, tidak ketutup bangunan
    KEY.rotation_euler=(V(target)-KEY.location).to_track_quat('-Z','Y').to_euler()
    RIM.location=(target[0],target[1]+3.4,4.6)
    RIM.rotation_euler=(V(target)-RIM.location).to_track_quat('-Z','Y').to_euler()

# ---------- 12 panel ----------
def panel(n):
    reset_all()
    if n==1:  # wide 3/4 kampung malam ramai lampu menyala
        set_mode('MALAM'); sy_face('senyum')
        pose(SY,(-1.6,-4.2,0),(.35,-1),'lambai')
        pose(RT,(1.9,-3.0,0),(-.3,-1),'tunjuk')
        pose(FB,(-3.9,.6,0),(.5,-1),'idle')
        pose(WARGA[0],(-4.3,-5.2,0),(.4,-1),'idle'); pose(WARGA[1],(4.0,.4,0),(-.5,-1),'lambai')
        pose(WARGA[2],(-2.6,4.2,0),(.3,-1),'idle'); pose(WARGA[3],(2.4,6.8,0),(-.4,-1),'idle')
        camera((-3.0,-13.8,6.4),(.2,2.5,2.2),30,5.6)
    elif n==2:  # gerbang belakang malam zombie mata menyala muncul
        set_mode('MALAM')
        for i,z in enumerate(ZOMBIES[:5]):
            pose(z,(-.6+i*1.85,15.6-(i%2)*1.1,0),(-.15,-1),'zombie')
        pose(ZTUA,(3.1,16.9,0),(0,-1),'zombie')
        pose(SY,(-2.3,9.6,0),(.45,1),'panik')  # punggung Syauqi foreground
        camera((-1.4,6.2,3.6),(2.8,15.8,2.4),34,3.2)
    elif n==3:  # close-up 3/4 Syauqi pegang kentongan, gantung disembunyikan
        set_mode('MALAM'); sy_face('panik'); sc.view_settings.exposure=.62
        pose(SY,(-.4,-.2,0),(.3,-1),'idle',armL=(-.35,.3),armR=(-1.32,-.30),head=(.04,0,-.07))
        held_kentongan((-.4,-.2,0),(.3,-1),1.78)
        pose(RT,(3.6,3.9,0),(-.6,-1),'bengong')
        camera((-2.2,-4.7,2.95),(.15,1.35,1.95),38,2.8)
    elif n==4:  # OTS garis kapur zombie berhenti garuk kepala
        set_mode('MALAM'); sy_face('panik')
        pose(SY,(-2.7,-2.9,0),(.35,1),'idle',armL=(-.85,.35),armR=(-1.32,-.30))
        held_kentongan((-2.7,-2.9,0),(.35,1),1.72)
        for i,z in enumerate(ZOMBIES[:5]):
            pose(z,(-3.4+i*1.8,4.3+(i%2)*.7,0),(-.1,-1),'garuk' if i==2 else 'zombie')
        camera((-.1,-6.1,3.2),(.2,3.8,1.85),36,3.2)
    elif n==5:  # close-up kentongan retak + kaleng kerupuk kosong
        set_mode('MALAM'); sy_face('bingung'); sc.view_settings.exposure=.6
        RETAK.location=(-.8,.9,0); RETAK.rotation_euler=(0,0,math.radians(-32)); hide(RETAK,True)
        hide(KENTO_GANTUNG,False)
        pose(SY,(2.0,2.7,0),(-.8,-.5),'bengong',head=(.42,0,-.1))
        camera((-2.3,-3.9,3.5),(.15,1.35,1.05),40,2.8)
    elif n==6:  # zombie pegang perut menghadap warung (muka 3/4 ke kamera)
        set_mode('MALAM'); sc.view_settings.exposure=.58
        pose(ZOMBIES[0],(-2.2,3.0,0),(-.55,-.75),'perut')
        pose(ZOMBIES[1],(-.3,4.5,0),(-.6,-.7),'zombie'); pose(ZOMBIES[2],(-3.9,4.9,0),(-.5,-.8),'perut')
        sy_face('bingung'); pose(SY,(1.3,1.7,0),(-.85,.3),'bengong')
        camera((-0.5,-6.1,3.25),(-2.3,3.5,1.95),36,3.2)
    elif n==7:  # depan warung terang Bu Febby buka toples
        set_mode('MALAM'); sy_face('kaget'); sc.view_settings.exposure=.68
        pose(FB,(-4.55,4.0,0),(.35,-1),'idle',armL=(-.4,.2),armR=(-1.85,-.35))
        TOPLES_BUKA.rotation_euler=(math.radians(-58),0,math.radians(18))
        TOPLES_BUKA.location=(-0.35,-1.62,2.82)  # tutup terangkat miring di atas toplesnya
        camera((-0.2,-2.7,3.25),(-6.0,5.2,2.25),36,3.2)
    elif n==8:  # zombie antre rapi depan warung Pak RT bengong
        set_mode('MALAM')
        for i,z in enumerate(ZOMBIES[:5]):
            pose(z,(-4.6+i*1.55,3.1+i*.55,0),(-.85,.45),'zombie',armL=(-.7,.15),armR=(-.7,-.15),lean=.05)
        pose(FB,(-6.1,4.5,0),(.6,-.8),'tunjuk')
        pose(RT,(1.9,.1,0),(-.25,-1),'bengong',head=(0,0,.2))
        sy_face('bingung'); pose(SY,(-.4,6.6,0),(.55,-.8),'idle')
        camera((4.4,-5.6,3.7),(-2.6,4.0,2.0),33,4.0)
    elif n==9:  # gang sempit jemuran zombie celana Pak RT di kepala
        set_mode('MALAM'); sy_face('kaget'); sc.view_settings.exposure=.68
        pose(ZOMBIES[1],(-9.4,-7.15,0),(.2,-1),'zombie')
        CELANA.location=(-9.4,-7.15,3.38); CELANA.rotation_euler=(math.radians(6),0,yaw_to((.2,-1))); hide(CELANA,True)
        pose(SY,(-7.9,-10.4,0),(-.45,1),'panik')
        camera((-9.0,-13.2,3.4),(-9.4,-6.9,2.3),36,3.2)
    elif n==10:  # subuh zombie tua melambai gerbang kamboja
        set_mode('SUBUH'); sy_face('senyum')
        pose(ZTUA,(2.55,15.7,0),(-.15,-1),'lambai')
        pose(ZOMBIES[0],(1.2,16.6,0),(0,-1),'lambai'); pose(ZOMBIES[1],(5.0,16.5,0),(0,-1),'zombie')
        pose(SY,(-1.9,10.4,0),(.5,1),'lambai')
        pose(RT,(-4.3,11.8,0),(.55,1),'idle')
        camera((-1.1,6.8,3.6),(2.8,15.9,2.5),34,3.6)
    elif n==11:  # Syauqi menunduk kaget sandal kiri hilang, Bu Febby pegang sandal
        set_mode('SUBUH'); sy_face('kaget')
        pose(SY,(-1.0,1.2,0),(.3,-1),'panik',head=(.45,0,.05),armL=(-.7,.5),armR=(-.7,-.5),legL=.58,legR=-.08)
        pose(FB,(2.1,2.2,0),(-.5,-1),'idle',armL=(-.3,.15),armR=(-1.55,-.35))
        SANDAL.location=(1.5,.8,1.9); SANDAL.scale=(1.35,1.35,1.35); SANDAL.rotation_euler=(math.radians(-55),0,math.radians(25)); hide(SANDAL,True)
        hide(SY['legL_shoe'],False); hide(SY['legL_foot'],True)  # sandal kiri hilang, kaki telanjang terangkat
        pose(RT,(4.4,4.4,0),(-.7,-.7),'bengong')
        camera((-3.1,-6.4,3.2),(.45,1.95,1.7),38,2.8)
    elif n==12:  # wide subuh ceria trio depan pos ronda kentongan baru
        set_mode('SUBUH'); sy_face('senyum')
        hide(KENTO_GANTUNG,False); KENTO_BARU.location=(1.15,4.35,0); hide(KENTO_BARU,True)
        pose(SY,(.4,.6,0),(.25,-1),'lambai')
        pose(RT,(2.9,1.2,0),(-.2,-1),'lambai')
        pose(FB,(-2.1,1.3,0),(.35,-1),'idle',armR=(-2.4,-.4))
        pose(WARGA[0],(-4.4,-1.2,0),(.4,-1),'idle'); pose(WARGA[1],(5.2,-.6,0),(-.4,-1),'lambai')
        camera((-2.2,-8.8,4.3),(1.35,2.6,2.3),32,4.5)

panels=[int(a) for a in ARGS if a.isdigit()] or list(range(1,13))
os.makedirs(os.path.join(DIR,'panel'),exist_ok=True)
for n in panels:
    panel(n)
    out=os.path.join(DIR,'panel',f'panel-{n:02d}'+('-preview' if PREVIEW else '')+'.png')
    sc.render.filepath=out; bpy.ops.render.render(write_still=True)
    print('PANEL_OK',n,out,'objek',len(bpy.data.objects),flush=True)
if not PREVIEW and panels in (list(range(1,13)),[9,10,11,12]):
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(DIR,'contact-sheet-zombie-12.blend'))
print('SELESAI CONTACT SHEET 12')
