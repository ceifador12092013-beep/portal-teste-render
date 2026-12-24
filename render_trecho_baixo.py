# Render de um trecho de frames do portal dentro de portal (qualidade mais baixa).
# Uso: blender -b portal-dentro-portal.blend --python render_trecho_baixo.py -- INICIO FIM
import bpy, os, sys

argv = sys.argv[sys.argv.index("--") + 1:]
inicio, fim = int(argv[0]), int(argv[1])
sc = bpy.context.scene
# 480p vertical, qualidade mais baixa: menos amostras + denoiser, bem mais rapido.
sc.render.resolution_x, sc.render.resolution_y = 480, 854
sc.render.resolution_percentage = 100
sc.render.fps = 24
sc.render.engine = "CYCLES"
sc.cycles.samples = 8
sc.cycles.use_adaptive_sampling = True
sc.cycles.adaptive_threshold = 0.1
sc.cycles.adaptive_min_samples = 8
sc.cycles.use_denoising = True
sc.render.image_settings.file_format = "PNG"
os.makedirs("frames", exist_ok=True)
for f in range(inicio, fim + 1):
    sc.frame_set(f)
    sc.render.filepath = os.path.join("frames", "frame_%04d.png" % f)
    bpy.ops.render.render(write_still=True)
    print("frame pronto", f, flush=True)
print("trecho completo", inicio, fim)
