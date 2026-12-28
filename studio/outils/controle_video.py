#!/usr/bin/env python3
"""Contrôle technique d'une vidéo avant publication (ffmpeg et ffprobe requis).

Code de sortie : 0 = rien de bloquant, 1 = à corriger, 2 = contrôle impossible.
"""
import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

DUREES = {  # secondes (min, max)
    ("cosmobuds", "short"): (15, 45),
    ("cosmobuds", "long"): (120, 900),
    ("tilt-lane", "short"): (15, 60),
    ("tilt-lane", "long"): (180, 360),
}


def executer(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True, errors="replace")
    if r.returncode:
        print("Contrôle impossible :", r.stderr.strip()[-500:], file=sys.stderr)
        sys.exit(2)
    return r


def intervalles(log, nom):
    """Paires (début, fin) d'un filtre *detect ; fin = None si elle va au bout."""
    debuts = [float(x) for x in re.findall(nom + r"_start: ?(-?[\d.]+)", log)]
    fins = [float(x) for x in re.findall(nom + r"_end: ?(-?[\d.]+)", log)]
    return [(d, fins[i] if i < len(fins) else None) for i, d in enumerate(debuts)]


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("fichier", type=Path)
    p.add_argument("--format", choices=["short", "long"], required=True)
    p.add_argument("--chaine", choices=["cosmobuds", "tilt-lane"], required=True)
    p.add_argument("--planche", type=Path, help="dossier où écrire les images à regarder")
    a = p.parse_args()

    if not a.fichier.is_file():
        print("Contrôle impossible : fichier introuvable :", a.fichier, file=sys.stderr)
        return 2
    if not (shutil.which("ffmpeg") and shutil.which("ffprobe")):
        print("Contrôle impossible : ffmpeg et ffprobe sont absents.", file=sys.stderr)
        return 2

    src = str(a.fichier.resolve())
    info = json.loads(executer(["ffprobe", "-v", "error", "-show_streams", "-show_format",
                                "-of", "json", src]).stdout)
    video = next((s for s in info["streams"] if s["codec_type"] == "video"), None)
    audio = next((s for s in info["streams"] if s["codec_type"] == "audio"), None)
    if not video:
        print("Contrôle impossible : aucune piste vidéo.", file=sys.stderr)
        return 2

    bloquants, avis = [], []
    duree = float(info["format"]["duration"])
    l, h = video["width"], video["height"]
    num, den = map(int, video["avg_frame_rate"].split("/"))
    ips = num / den if den else 0

    attendu = (1080, 1920) if a.format == "short" else (1920, 1080)
    if (l, h) != attendu:
        # Une autre définition du même rapport passe, un mauvais rapport non.
        meme_rapport = abs(l / h - attendu[0] / attendu[1]) < 0.01
        (avis if meme_rapport else bloquants).append(
            f"image {l}x{h}, attendu {attendu[0]}x{attendu[1]}")
    mini, maxi = DUREES[(a.chaine, a.format)]
    if not mini <= duree <= maxi:
        avis.append(f"durée {duree:.1f} s, habituelle {mini} à {maxi} s")

    log = executer(["ffmpeg", "-hide_banner", "-nostdin", "-i", src, "-map", "0:v:0", "-vf",
                    "blackdetect=d=0.5:pix_th=0.05,freezedetect=n=-60dB:d=2",
                    "-an", "-f", "null", "-"]).stderr
    for d, f in re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", log):
        texte = f"écran noir de {float(d):.1f} à {float(f):.1f} s"
        (bloquants if float(d) < 0.1 else avis).append(texte)
    for d, f in intervalles(log, "freeze"):
        avis.append(f"image figée de {d:.1f} à {duree if f is None else f:.1f} s")

    niveau = pic = None
    if not audio:
        bloquants.append("aucune piste audio")
    else:
        log = executer(["ffmpeg", "-hide_banner", "-nostdin", "-i", src, "-map", "0:a:0", "-af",
                        "silencedetect=n=-50dB:d=2,ebur128=peak=true", "-f", "null", "-"]).stderr
        for d, f in intervalles(log, "silence"):
            avis.append(f"silence de {max(d, 0):.1f} à {duree if f is None else f:.1f} s")
        resume = log[log.rfind("Summary:"):]
        m = re.search(r"I:\s+(-?[\d.]+|-inf) LUFS", resume)
        t = re.search(r"Peak:\s+(-?[\d.]+|-inf) dBFS", resume)
        niveau, pic = (float(x.group(1)) if x else None for x in (m, t))
        if niveau is not None and niveau <= -60:
            bloquants.append("piste audio muette")
        elif niveau is not None and not -18 <= niveau <= -11:
            avis.append(f"volume {niveau} LUFS, viser environ -14")
        if pic is not None and pic > 0:
            avis.append(f"son saturé, crête {pic} dBFS")
        if pic == float("-inf"):
            pic = None  # -Infinity n'est pas du JSON valide

    if a.planche:
        a.planche.mkdir(parents=True, exist_ok=True)
        n = 12 if a.format == "short" else 24
        for i in range(n):  # image 0 = toute première image
            executer(["ffmpeg", "-hide_banner", "-loglevel", "error", "-nostdin", "-y",
                      "-ss", f"{duree * i / n:.3f}", "-i", src, "-frames:v", "1",
                      "-vf", "scale=540:-2", str(a.planche / f"image_{i:02d}.jpg")])

    with a.fichier.open("rb") as f:
        empreinte = hashlib.file_digest(f, "sha256").hexdigest()
    print(json.dumps({
        "verdict_technique": "À CORRIGER" if bloquants else "RIEN DE BLOQUANT",
        "bloquants": bloquants, "a_regarder": avis,
        "mesures": {"duree_s": round(duree, 2), "image": f"{l}x{h}", "images_par_s": round(ips, 2),
                    "volume_lufs": niveau, "crete_dbfs": pic, "sha256": empreinte},
    }, ensure_ascii=False, indent=2))
    return 1 if bloquants else 0


if __name__ == "__main__":
    sys.exit(main())
