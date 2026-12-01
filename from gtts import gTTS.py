from gtts import gTTS
from moviepy.editor import AudioFileClip, ColorClip, CompositeVideoClip, TextClip

# 1. Define tus diapositivas de estudio (Título, Texto en pantalla, Narración)
diapositivas = [
    {
        "titulo": "Concepto 1: Leyes de Newton",
        "texto": (
            "Primera Ley (Inercia):\nTodo cuerpo permanece en reposo o MRU\na"
            " menos que actúe una fuerza neta."
        ),
        "voz": (
            "Comencemos con la primera ley de Newton, o ley de la inercia."
            " Todo cuerpo mantiene su estado de reposo o movimiento rectilíneo"
            " uniforme si no actúa una fuerza neta sobre él."
        ),
    },
    {
        "titulo": "Concepto 2: Segunda Ley",
        "texto": "F = m · a\nLa aceleración es proporcional a la fuerza neta.",
        "voz": (
            "La segunda ley establece que la fuerza neta es igual a la masa"
            " por la aceleración."
        ),
    },
]

clips_finales = []

for i, slide in enumerate(diapositivas):
  # Generar audio con voz en español
  archivo_audio = f"audio_{i}.mp3"
  tts = gTTS(text=slide["voz"], lang="es")
  tts.save(archivo_audio)

  audio_clip = AudioFileClip(archivo_audio)
  duracion = audio_clip.duration + 0.5  # Medio segundo de pausa al final

  # Crear fondo oscuro (1280x720)
  fondo = ColorClip(size=(1280, 720), color=(24, 24, 36), duration=duracion)

  # Crear textos (requiere ImageMagick instalado; si da error, usa Pillow)
  txt_titulo = TextClip(
      slide["titulo"], fontsize=50, color="#A78BFA", font="Arial-Bold"
  )
  txt_titulo = txt_titulo.set_position(("center", 120)).set_duration(duracion)

  txt_cuerpo = TextClip(
      slide["texto"],
      fontsize=36,
      color="white",
      font="Arial",
      method="caption",
      size=(1000, None),
  )
  txt_cuerpo = txt_cuerpo.set_position(("center", 300)).set_duration(duracion)

  # Combinar imagen, texto y audio
  video_slide = CompositeVideoClip([fondo, txt_titulo, txt_cuerpo]).set_audio(
      audio_clip
  )
  clips_finales.append(video_slide)

# Unir todas las diapositivas y exportar
from moviepy.editor import concatenate_videoclips

video_completo = concatenate_videoclips(clips_finales)
video_completo.write_videofile("video_estudio.mp4", fps=24)