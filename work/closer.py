import bpy,numpy as np,sys
from pathlib import Path
P=Path(__file__).parent.resolve()
src=P.parent.parent/'Ashley_Face'/'Ashley_FaceStudy.blend'
dest=P.parent/'Ashley_Closer.blend'
bpy.ops.wm.open_mainfile(filepath=str(src),load_ui=False)
s=bpy.context.scene;old=s.camera
cam=old.copy();cam.data=old.data.copy()
cam.data.animation_data.action=old.data.animation_data.action.copy()
cam.data.animation_data.action.name='06 · 近景焦距'
cam.name='06 · 近景 | Close';cam.data.name='06 · 近景'
old.users_collection[0].objects.link(cam);s.camera=cam
fac=1.04
ad=cam.data.animation_data
for fc in next(b for b in ad.action.layers[0].strips[0].channelbags if b.slot_handle==ad.action_slot_handle).fcurves:
 if fc.data_path not in ('lens','shift_y'):continue
 for k in fc.keyframe_points:
  for c in (k.co,k.handle_left,k.handle_right):
   c.y=fac*c.y+(.013 if fc.data_path=='shift_y' else 0.)
 fc.update()
for screen in bpy.data.screens:
 for area in screen.areas:
  if area.type=='VIEW_3D' and area.spaces.active.camera==old:area.spaces.active.camera=cam
obj=max((o for o in s.objects if o.type=='MESH'),key=lambda o:len(o.data.vertices))
mesh=obj.data;vs=np.empty((len(mesh.vertices),3),'f')
mesh.vertices.foreach_get('co',vs.ravel())
mi=np.zeros(len(mesh.vertices),int)
for p in mesh.polygons:
 mi[list(p.vertices)]=p.material_index
hands=np.where((np.abs(vs[:,0])>.556)&np.isin(mi,[1,17,24]))[0]
crown=np.where(mi==14)[0]
dg=bpy.context.evaluated_depsgraph_get()
def proj(pts,mat):
 v=pts@mat[:,:3].T+mat[:,3]
 return (v[:,:2]/v[:,3:]+1)*.5
stats=[]
for i in range(1,559):
 s.frame_set(i)
 e=obj.evaluated_get(dg);e.data.vertices.foreach_get('co',vs.ravel())
 M=np.array(cam.calc_matrix_camera(dg,x=1080,y=1920)@cam.matrix_world.inverted()@e.matrix_world)
 h=proj(vs[hands],M);c=proj(vs[crown],M)
 stats.append((min(h[:,0].min(),1.-h[:,0].max())*1080,(1.-c[:,1].max())*1920,cam.data.lens/old.data.lens))
 if i in [12,315,365,527]:print('FRAME',i,'MARGINS (px), zoom',np.round(stats[-1],4))
stats=np.array(stats)
print('MIN',stats.min(0),'AT',stats.argmin(0)+1,'MAX',stats.max(0))
print('NARROW',[(i+1,round(x[0],2)) for i,x in enumerate(stats) if x[0]<17][:35],flush=True)
if min(stats.min(0)[:2])<9:raise ValueError('margin too small')
assert np.allclose(stats[:,2],fac,atol=0.00001)
s.frame_set(365)
s.render.filepath='//Close/Ashley_'
bpy.ops.wm.save_as_mainfile(filepath=str(dest),compress=True)


