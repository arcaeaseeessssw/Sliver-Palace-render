import bpy,sys
from pathlib import Path
P=Path(__file__).parent.resolve()
bpy.ops.wm.open_mainfile(filepath=str(P.parent/'Ashley_Closer.blend'),load_ui=False)
s=bpy.context.scene
exec((P.parent.parent/'Ashley_Face'/'work'/'opt.py').read_text(encoding='utf8'))
for f,name in [(365,'01_Paws'),(315,'02_Smile'),(527,'03_Wink'),(12,'04_Laugh')]:
 s.frame_set(f)
 assert s.camera.name.startswith('06')
 print('FRAME',f,s.camera.data.lens,s.camera.data.shift_y,flush=True)
 s.render.filepath=str(P.parent/(name+'.png'))
 bpy.ops.render.render(write_still=True)

