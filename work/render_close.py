import bpy,sys
from pathlib import Path
P=Path(__file__).resolve().parent
bpy.ops.wm.open_mainfile(filepath=str(P.parent/'Ashley_Closer.blend'),load_ui=False)
s=bpy.context.scene
assert s.camera.name.startswith('06') and s.render.engine=='CYCLES'
prefs=bpy.context.preferences.addons['cycles'].preferences
prefs.compute_device_type='OPTIX';prefs.get_devices()
for d in prefs.devices:d.use=d.type=='OPTIX'
s.cycles.device='GPU'
s.render.use_persistent_data=True;s.render.use_sequencer=False
s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB'
s.render.image_settings.compression=12
s.render.resolution_x=1080;s.render.resolution_y=1920;s.render.resolution_percentage=100
s.render.use_border=False;s.render.use_crop_to_border=False
s.render.fps=30;s.render.fps_base=1
s.frame_start=1;s.frame_end=558;s.frame_step=1
s.cycles.use_adaptive_sampling=True;s.cycles.adaptive_min_samples=16;s.cycles.samples=64
s.cycles.use_denoising=True
s.render.use_overwrite=False;s.render.use_placeholder=False
s.render.filepath=str(P/'frames'/'nya_')
s.frame_set(1)
audio=next(x for x in s.sequence_editor.strips if x.type=='SOUND')
assert audio.frame_start==1 and audio.sound.packed_file
(P/'motion_audio.wav').write_bytes(audio.sound.packed_file.data)
print('START', s.camera.name, s.cycles.samples, s.cycles.adaptive_min_samples, s.cycles.adaptive_threshold,s.cycles.denoiser,s.frame_end, audio.name,flush=True)
bpy.ops.render.render(animation=True)

