"""Monta o vídeo sem áudio com capturas reais e textos explicativos.

Requer Pillow e ffmpeg no PATH. Não grava tela nem simula respostas.
"""
from pathlib import Path
import json
import subprocess
import sys
import textwrap

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "video"
FRAMES = OUT / "quadros"
FRAMES.mkdir(parents=True, exist_ok=True)
NAVY, CYAN, WHITE, MUTED = "#101C30", "#48DCC5", "#F5F7FA", "#B9C8D9"
FONT_DIR = Path("C:/Windows/Fonts")
PARTICIPANTS = ("Tassiana Oliveira", "Tullio Oliveira")


def font(size, bold=False, mono=False):
    name = "consola.ttf" if mono else ("arialbd.ttf" if bold else "arial.ttf")
    return ImageFont.truetype(str(FONT_DIR / name), size)


def wrapped(draw, text, xy, fnt, fill, width, gap=8):
    x, y = xy
    for paragraph in text.split("\n"):
        line = ""
        for word in paragraph.split():
            candidate = (line + " " + word).strip()
            if line and draw.textlength(candidate, font=fnt) > width:
                draw.text((x, y), line, font=fnt, fill=fill)
                y += fnt.size + gap
                line = word
            else:
                line = candidate
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + gap
    return y


SCENES = json.loads((ROOT / "cenas.json").read_text(encoding="utf-8-sig"))


def canvas(index, scene):
    im = Image.new("RGB", (1280, 720), NAVY)
    d = ImageDraw.Draw(im)
    d.text((48, 25), "COMPUTAÇÃO SERVERLESS", font=font(18, True), fill=CYAN)
    credits = " e ".join(PARTICIPANTS)
    d.text((1232 - d.textlength(credits, font=font(18)), 25), credits, font=font(18), fill=MUTED)
    d.line((48, 61, 1232, 61), fill="#31445B", width=1)
    d.text((48, 83), scene["title"], font=font(42, True), fill=WHITE)
    d.text((48, 680), "Capturas reais do Playground · vídeo base sem áudio", font=font(18), fill=MUTED)
    d.text((1168, 680), f"{index + 1:02}/08", font=font(18), fill=CYAN)
    d.rectangle((0, 715, 1280 * (index + 1) / 8, 719), fill=CYAN)
    if scene.get("code"):
        code = scene["code_excerpt"]
        y = 158
        for line in code.splitlines():
            d.text((64, y), line, font=font(20, mono=True), fill=WHITE)
            y += 27
        d.text((64, 612), "Trechos do Worker: consulta externa e cálculo. A versão completa valida os dados.",
               font=font(23), fill=CYAN)
    elif scene.get("architecture"):
        for y, number, title, desc in [
            (150, "01", "Navegador envia", "CEP, peso e valor via POST /api/frete."),
            (265, "02", "Worker consulta ViaCEP", "O serviço devolve cidade e estado reais."),
            (380, "03", "Função calcula", "Valida a entrada e aplica as regras de frete."),
            (495, "04", "Resposta JSON", "A tela mostra preço, endereço, status e identificador."),
        ]:
            d.text((60, y), number, font=font(46, True), fill=CYAN)
            d.text((170, y + 3), title, font=font(32, True), fill=WHITE)
            d.text((170, y + 52), desc, font=font(23), fill=MUTED)
        d.text((60, 612), "Teste no Playground, sem provisionar uma VM.", font=font(26), fill=WHITE)
    elif scene.get("summary"):
        d.text((60, 170), "Entrada", font=font(25, True), fill=CYAN)
        d.text((590, 170), "Resposta verificada", font=font(25, True), fill=CYAN)
        rows = [("CEP 01001000 / R$ 120", "Frete R$ 24,00"),
                ("CEP 01001000 / R$ 250", "Frete grátis"), ("CEP 99999999", "HTTP 404 / CEP inexistente")]
        for j, (entry, answer) in enumerate(rows):
            y = 235 + j * 85
            d.text((60, y), entry, font=font(29, mono=True), fill=WHITE)
            d.text((590, y), answer, font=font(26), fill=WHITE)
            d.line((60, y + 58, 1200, y + 58), fill="#31445B", width=1)
        wrapped(d, "Consulta de CEP real. Frete com regras fictícias. Código, capturas e vídeo salvos para a apresentação.",
                (60, 535), font(27), MUTED, 1140)
    else:
        capture = Image.open(ROOT / "capturas" / scene["image"]).convert("RGB")
        capture.thumbnail((437, 599))
        im.paste(capture, (794 + (437 - capture.width) // 2, 70))
        y = wrapped(d, scene["body"], (48, 165), font(28), MUTED, 690)
        if scene.get("request"):
            y += 32
            d.text((48, y), scene["request"], font=font(33, mono=True), fill=CYAN)
            y += 70
        else:
            y += 50
        y = wrapped(d, scene["emphasis"], (48, y), font(34, True), WHITE, 680) + 28
        wrapped(d, scene["detail"], (48, y), font(26), MUTED, 680)
    return im


def timecode(seconds, srt=False):
    whole = int(seconds)
    if srt:
        return f"{whole // 3600:02}:{whole // 60 % 60:02}:{whole % 60:02},{round((seconds-whole)*1000):03}"
    return f"{whole // 60:02}:{whole % 60:02}"


def main(render_video=True):
    start = 0
    cue = 1
    subtitles = []
    script = ["# Roteiro de narração posterior", "",
              "Integrantes: Tassiana Oliveira e Tullio Oliveira. Todas as falas estão divididas somente entre os dois.", "",
              "Vídeo base sem áudio, duração de 3 minutos. As cenas usam capturas reais dos testes e telas explicativas. Não é uma gravação contínua da navegação.", "",
              "Este roteiro acompanha somente o vídeo de reserva de 3 minutos. Para a apresentação ao vivo dos 12 slides, usem ROTEIRO_TASSIANA.md e ROTEIRO_TULLIO.md. No slide 9, abram o link da página publicada.", "",
              "Gravem as vozes depois, seguindo os intervalos abaixo. Não abram o site durante a reprodução do vídeo de reserva. As falas ao vivo têm suas próprias ações e passagens.", ""]
    concat = []
    for i, scene in enumerate(SCENES):
        path = FRAMES / f"cena-{i + 1:02}.png"
        if render_video:
            canvas(i, scene).save(path)
        concat += [f"file 'quadros/{path.name}'", f"duration {scene['duration']}"]
        end = start + scene["duration"]
        script += [f"## {timecode(start)}–{timecode(end)} · {scene['who']} · {scene['title']}", "", scene["speech"], ""]
        chunks = textwrap.wrap(scene["speech"], width=140, break_long_words=False, break_on_hyphens=False)
        total = sum(len(c) for c in chunks)
        cursor = float(start)
        for text in chunks:
            duration = scene["duration"] * len(text) / total
            stop = cursor + duration
            subtitles += [str(cue), f"{timecode(cursor, True)} --> {timecode(stop, True)}",
                          "\n".join(textwrap.wrap(text, width=70)), ""]
            cursor = stop
            cue += 1
        start = end
    concat += ["file 'quadros/cena-08.png'"]
    (OUT / "sequencia.txt").write_text("\n".join(concat) + "\n", encoding="utf-8")
    (ROOT / "ROTEIRO_NARRACAO.md").write_text("\n".join(script), encoding="utf-8")
    (OUT / "LEGENDAS_NARRACAO.srt").write_text("\n".join(subtitles), encoding="utf-8-sig")
    (ROOT / "cenas.json").write_text(json.dumps(SCENES, ensure_ascii=False, indent=2), encoding="utf-8")
    output = OUT / "DEMONSTRACAO_SERVERLESS_SEM_AUDIO.mp4"
    if render_video:
        subprocess.run([
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "warning", "-f", "concat", "-safe", "0",
            "-i", str(OUT / "sequencia.txt"), "-vf", "fps=30,format=yuv420p",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-t", str(start),
            "-an", "-movflags", "+faststart", str(output),
        ], check=True)
    print(json.dumps({"video": str(output), "duracao_segundos": start, "cenas": len(SCENES)}, ensure_ascii=False))


if __name__ == "__main__":
    main(render_video="--text-only" not in sys.argv)
