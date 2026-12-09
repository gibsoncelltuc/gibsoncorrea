"""teste de rosto: um personagem em close passando por todas as emocoes (blender -b -P face_test.py)"""
import bpy, sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import motor3d as M
from motor3d import Ator, key, toon, make
EXS = ['neutral', 'happy', 'laugh', 'sad', 'angry', 'shocked', 'scared', 'worried', 'determined', 'grit', 'smug', 'pain', 'strain', 'kind', 'proud', 'serious']
SEG = 30; NF = SEG * len(EXS)
sc = M.reset(NF); sc.render.fps = 30
CH = os.environ.get('CH', 'VT')
CFG = dict(VT=dict(shirt='#2f6fd6', pants='#1d2b4d', skin='#f6cfa8', hair='#2b2330', iris='#7a4a26', shoe='#e8443a', hairstyle='spiky', numero='7', sleeves='long', legs='long', stripe='#ffffff'),
           RF=dict(shirt='#e2382f', pants='#7a1b22', skin='#eec08f', hair='#f2b93b', iris='#2f8f55', shoe='#1f1f24', hairstyle='topete', numero='1', stripe='#ffd23a'),
           PT=dict(shirt='#f4f4f4', pants='#9aa0a8', skin='#c99067', hair='#1a1a1a', iris='#3a2a1e', shoe='#1f1f24', hairstyle='short', cap='#c0392b', numero='9', stripe='#c0392b'),
           AV=dict(shirt='#8a7a62', pants='#4a3d30', skin='#e6b48c', hair='#ece8e0', brow='#f4f1ea', iris='#5a4632', shoe='#3a2a1e', hairstyle='avo', mustache='#f1eee8', bushy=True, apron='#6b4a2e', belly=1.12))[CH]
A = Ator(CH, CFG)
for i, e in enumerate(EXS): A.seg(i * SEG, (i + 1) * SEG, M.A_idle, at=(0, 0, 0), expr=e, k=0.3)
M.CUTS = set()
A.bake(seed=1)
make('cube', (0, 1.5, 1.5), (3, 0.05, 2), mat=toon('bg', '#9fc6e8', flat=True))
cam_d = bpy.data.cameras.new('cam'); cam = bpy.data.objects.new('cam', cam_d); M.COL.objects.link(cam); sc.camera = cam
cam_d.sensor_fit = 'VERTICAL'; cam_d.sensor_height = 24; cam_d.lens = 50; cam.location = (0.25, -1.55, 1.68)
tgt = bpy.data.objects.new('tgt', None); M.COL.objects.link(tgt); tgt.location = (0, 0, 1.62)
bpy.ops.object.light_add(type='SUN', location=(0, 0, 50)); sun = bpy.context.object
sun.rotation_euler = (math.radians(52), 0, math.radians(-30)); sun.data.energy = 3.2
sc.world = bpy.data.worlds.new('w'); sc.world.use_nodes = True
sc.world.node_tree.nodes['Background'].inputs[0].default_value = (0.32, 0.38, 0.48, 1); sc.world.node_tree.nodes['Background'].inputs[1].default_value = 0.5
for j in range(3): key(cam, 'location', j, [(0, cam.location[j]), (NF, cam.location[j])]); key(tgt, 'location', j, [(0, tgt.location[j]), (NF, tgt.location[j])])
import exp3d
exp3d.run(os.path.join(HERE, 'web3d', 'data_face'), NF, cam, tgt)
