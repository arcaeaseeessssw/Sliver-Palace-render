import bpy
from pathlib import Path
bpy.ops.wm.open_mainfile(filepath=str(Path('../Ashley_Closer.blend').resolve()))
s=bpy.context.scene
for ob in s.objects:
 if ob.type=='CAMERA' and ob.data.animation_data and ob.data.animation_data.action:
  ad=ob.data.animation_data
  print('camera',ob.name,ob.data.name,ad.action.name,ad.action_slot_handle,ob.data.lens,ob.data.shift_y)
  for bag in ad.action.layers[0].strips[0].channelbags:
   print('bag',bag.slot_handle,[(fc.data_path,len(fc.keyframe_points),tuple(fc.keyframe_points[0].co)) for fc in bag.fcurves])

