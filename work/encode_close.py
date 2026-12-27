from pathlib import Path
import subprocess as sp,sys,json
P=Path(__file__).resolve().parent
wav=P/'motion_audio.wav'
n=int(sys.argv[1]) if len(sys.argv)>1 else 558
dest=P.parent/'Ashley_Closer_1080p.mp4' if n==558 else P/'sample.mp4'
assert all((P/'frames'/f'nya_{i:04}.png').stat().st_size>50000 for i in range(1,n+1))
sp.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-framerate','30','-start_number','1','-i',str(P/'frames'/'nya_%04d.png'),'-i',str(wav),'-map','0:v','-map','1:a','-t',str(n/30),'-vf','scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv420p','-color_primaries','bt709','-colorspace','bt709','-color_trc','bt709','-c:v','libx264','-threads','6','-preset','slow','-crf','15','-g','60','-c:a','aac','-b:a','256k','-ar','48000','-movflags','+faststart','-metadata','title=厄什栗 · 喵！阿里嘎多～','-metadata','comment=动作：Aileen_71　模型编辑：神帝宇　模型版权所属：白银之城',str(dest)],check=True)
j=json.loads(sp.check_output(['ffprobe','-loglevel','error','-show_entries','stream=codec_name,width,height,r_frame_rate,duration,nb_frames,sample_rate,channels:format=duration,size','-of','json',str(dest)]))
print(j)
assert int(j['streams'][0]['nb_frames'])==n and j['streams'][0]['width']==1080 and j['streams'][0]['height']==1920
assert all(abs(float(t['duration'])-n/30)<.025 for t in j['streams'])
sp.run(['ffmpeg','-v','error','-xerror','-i',str(dest),'-f','null','-'],check=True)


