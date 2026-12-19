#!/usr/bin/env python3
"""Installe le pack HD de Ryuubu/PPSSPP en gardant nos textures francaises.

    python game/tools/installer_hd.py --source <dossier "HD UI"> [--textures <dossier PPSSPP>]

Le pack HD remplace 574 textures, dont les trois atlas de police et quatre
ecrans que nous avons deja traduits. PPSSPP ne lit qu'un seul textures.ini par
jeu : il faut donc fusionner, pas juxtaposer.

Deux details rendent la fusion possible :

  - Leur ini utilise `hash = xxh64` avec `reduceHash`, le notre `hash = quick`.
    L'algorithme est GLOBAL au jeu : nos empreintes deviennent invalides. Mais
    le segment central de l'empreinte est le meme dans les deux -- c'est par lui
    qu'on apparie, et on reprend ensuite LEUR empreinte pour designer NOS
    fichiers.
  - Leurs atlas sont nos atlas en x5 exactement, meme grille de 16 colonnes.

Ce que le script fait : copie leur pack, puis repointe les entrees qui nous
concernent vers nos fichiers francais. Ce qui n'est pas encore traduit en HD
reste donc en francais basse resolution plutot que de repasser en anglais HD.
"""

from __future__ import annotations

import argparse
import re
import shutil
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parents[2]
# Nos images francaises vivent dans le DEPOT, pas dans le dossier de PPSSPP :
# c'est la qu'elles sont versionnees. Le dossier de l'emulateur n'en est qu'une
# copie de travail, qu'on peut perdre sans rien perdre.
TRADUIT_HD = RACINE / "game" / "images" / "traduit" / "hd"

# segment central de notre empreinte -> notre fichier francais
#
# `19881115` (les phases de lune) n'y est PLUS, et c'est voulu. Cette texture
# ne porte que les icones ; leur version HD est meilleure que la notre et n'a
# aucun texte a traduire. Les libelles (NEW / FULL MOON / HALF) vivent dans une
# texture SEPAREE, `UI/MoonStatus.png` -- que nous n'avions jamais touchee : le
# bas de notre phases_lune_fr.png etait du travail invisible, le jeu n'en
# affichait rien. C'est elle qu'il faut traduire.
NOS = {
    "8327c4ac": "police_menu.png",
    "8327c5ac": "police_dlg_p0.png",
    "2b4f00c4": "police_dlg_p1.png",
    "ada68967": "press_any_button_fr.png",
    "2b4f0ecb": "menu_titre_fr.png",
    "4455fdfd": "mise_en_garde_fr.png",
    "2b4f0bc4": "phases_lune_texte_fr.png",  # MoonStatus
    # --- Images traduites directement en HD (24/10/2026) -------------------
    #
    # Ici la cle est l'empreinte ENTIERE, pas le segment central, et il le faut :
    # ce segment ne designe qu'une CLASSE (taille, format), et `8327c5ad` est
    # partage par les NEUF planches de fin en 2560x1280. S'en servir repointerait
    # les neuf vers le meme fichier. On a l'empreinte complete du pack pour ces
    # images-la, donc autant s'en servir -- le segment ne sert qu'a apparier nos
    # anciens fichiers basse resolution, qui n'ont pas d'empreinte HD a eux.
    "0000000093e2a1efc71360a0": "Absorb_fr.png",
    "00000000e0f37d3f49f5ebdb": "Crit_fr.png",
    "0000000096c98c57884d3e28": "Emotions_fr.png",
    "000000008225347d52288f99": "Miss_fr.png",
    "00000000c86c1de5ec909f97": "Reflect_fr.png",
    "00000000272bcd9e7a12ac2b": "StatusEffectShort_fr.png",
    "00000000f8655968684d93fd": "Weak_fr.png",
    "000000000ba21673ec2e5df8": "MapCharacters_fr.png",
    "0000000065e660b7a5b6aded": "AnalyzeText_fr.png",
    "000000008327c5adf532dab8": "BadEndStory_fr.png",
    "0000000065e660b77a1b8a93": "BattleInfoText_fr.png",
    "00000000c464a3afbf26f228": "BattleMenuWords_fr.png",
    "0000000065e663b736f518cc": "EquipText_fr.png",
    "000000008327c5adfb0ce6ff": "ErikoEnding_fr.png",
    "00000000c464a0afca2a3d58": "FusionKeyText_fr.png",
    "0000000065e660b7d9948c45": "FusionPageText_fr.png",
    "0000000065e660b64a99bab0": "FusionText_fr.png",
    "00000000e5e7b6e7446946bd": "FusionText2_fr.png",
    "000000008327c5ad53297935": "GoodEndStory_fr.png",
    "0000000070c02a876d85db11": "HelpText_fr.png",
    "000000008327c5ad0bdda5d4": "HidehikoEnding_fr.png",
    "00000000c464a0af0b2dc798": "ItemTypes_fr.png",
    "000000008327c5ad9ff06a07": "KeiEnding_fr.png",
    "000000008327c5ad7025982d": "MakiEnding_fr.png",
    "000000008327c5ad4960e903": "MasaoEnding_fr.png",
    "000000009fa6e19a745dcdac": "MenuOptions_fr.png",
    "0000000065e661b761e7a12f": "MenuPersona_fr.png",
    "0000000065e663b61497b8fe": "MenuStats_fr.png",
    "0000000061bc0bb52debae3f": "MenuWords_fr.png",
    "0000000065e661b9426242f8": "MovieTitleTime_fr.png",
    "0000000080850ef1f80c6513": "MovieMode_fr.png",
    "00000000d368d7009cbeedbd": "Block_fr.png",
    "00000000e89bf2aae442f4f2": "Guard_fr.png",
    "00000000a5feb4673faca5cb": "Skip_fr.png",
    "00000000c464a1a3ad5883a9": "Play_fr.png",
    "00000000f55ec57df8e1ab06": "Time_fr.png",
    "00000000f57242a8c0fedd0c": "YenItem_fr.png",
    "00000000c464a2aebd025708": "NameInput_fr.png",
    "00000000c464a0aeeebf94b0": "NumberInStock_fr.png",
    "0000000065e661b6701ebdf7": "PersonaOrder_fr.png",
    "000000005b17e70be030274d": "PersonaRank_fr.png",
    "0000000065e661b6c585e41d": "PersonaText_fr.png",
    "000000008327cbaca7f4c177": "ProtagEnding_fr.png",
    "000000008327c5ad23a9c891": "ReijiEnding_fr.png",
    "00000000c464a1a103febfb0": "SeeEquipped_fr.png",
    "00000000b2ea053f1084c255": "ShopEquipInfo_fr.png",
    "0000000065e661b6f3be7aa0": "ShopPriceText_fr.png",
    "0000000065e661b9aad4cd83": "ShortStats_fr.png",
    "000000008327caad0a3f6305": "SnowQueenBadEndingText_fr.png",
    "000000008327c5ad3c0a824c": "SnowQueenGoodEndingText_fr.png",
    "000000004455fdfc2217e809": "YukaEnding_fr.png",
    "000000008d805d591890a0b4": "StatButtons_fr.png",
    "0000000047929c1a4e560663": "MenuHPSP_fr.png",
    "00000000a3c25ec07a8889fd": "CharStatus_fr.png",
    "000000002e0321b425fcf218": "EXPEarned_fr.png",
    "0000000041e4d26841c759ff": "LevelUp_fr.png",
    "00000000116d685926df1509": "Result_fr.png",
    "00000000d0924a6a872797bb": "LV_fr.png",
}

LIGNE = re.compile(r"^\s*([0-9a-f]{16,32})\s*=\s*(\S.*?)\s*$")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--source", required=True, type=Path, help='le dossier "HD UI" decompresse')
    ap.add_argument(
        "--textures",
        type=Path,
        default=Path.home() / "Documents" / "PPSSPP" / "PSP" / "TEXTURES" / "ULUS10432",
    )
    ap.add_argument("--simuler", action="store_true", help="ne rien copier, seulement dire")
    ap.add_argument(
        "--anglais",
        action="store_true",
        help="laisser le pack HD en anglais : sert a photographier l'avant/apres "
        "dans des conditions IDENTIQUES, seule la langue changeant",
    )
    args = ap.parse_args(argv)

    src, dst = args.source, args.textures
    if not (src / "textures.ini").exists():
        print(f"  {src}/textures.ini introuvable", file=sys.stderr)
        return 1

    ini = (src / "textures.ini").read_text(encoding="utf-8", errors="replace")

    # Repointage : on garde LEUR empreinte, on change le fichier vise.
    #
    # Un fichier francais absent laisse l'entree HD intacte. Repointer vers le
    # vide afficherait un trou a la place de la texture -- pire que de l'anglais
    # en HD, et sans rien pour le signaler.
    remplaces, sorties, pas_prets = [], [], []
    for ligne in ini.splitlines():
        m = LIGNE.match(ligne)
        if m:
            empreinte, cible = m.groups()
            notre = None if args.anglais else next((f for seg, f in NOS.items() if seg in empreinte), None)
            if notre:
                if (dst / notre).exists() or (TRADUIT_HD / notre).exists() or (Path.cwd() / notre).exists():
                    sorties.append(f"{empreinte} = {notre}")
                    remplaces.append((cible, notre))
                    continue
                pas_prets.append((cible, notre))
        sorties.append(ligne)

    if args.anglais:
        print("  mode ANGLAIS : le pack HD reste intact, aucun fichier francais utilise.")
        print("  Sert a photographier l'avant/apres a conditions egales — repasser")
        print("  au francais en relancant ce script SANS --anglais.")
    else:
        print(f"  {len(remplaces)} texture(s) repointee(s) vers nos fichiers francais :")
        for leur, notre in remplaces:
            print(f"    {leur:<28} -> {notre}")

        for leur, notre in pas_prets:
            print(f"    {leur:<28} reste en anglais HD : {notre} n'existe pas encore")

        vises = {n for _, n in remplaces} | {n for _, n in pas_prets}
        for f in sorted(set(NOS.values()) - vises):
            print(f"    ATTENTION : {f} n'a trouve aucune entree dans leur ini", file=sys.stderr)

    if args.simuler:
        print("\n  (simulation, rien n'a ete ecrit)")
        return 0

    dst.mkdir(parents=True, exist_ok=True)

    # Nos fichiers francais doivent survivre a la copie : on les met de cote.
    a_garder = {}
    for f in set(NOS.values()) | {"mappings_images.txt"}:
        # le depot passe EN DERNIER : c'est lui qui gagne.
        for p in (dst / f, TRADUIT_HD / f):
            if p.exists():
                a_garder[f] = p.read_bytes()

    copies = 0
    for p in sorted(src.rglob("*")):
        if p.is_file() and p.name != "textures.ini":
            cible = dst / p.relative_to(src)
            cible.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(p, cible)
            copies += 1

    for f, contenu in a_garder.items():
        (dst / f).write_bytes(contenu)

    (dst / "textures.ini").write_text("\n".join(sorties) + "\n", encoding="utf-8")

    print(f"\n  {copies} textures HD copiees, {len(a_garder)} fichiers francais preserves")
    print(f"  -> {dst}")
    print("\n  Dans PPSSPP : Graphismes > Textures > Remplacement de textures = ON,")
    print("  et Enregistrement des nouvelles textures = OFF. Fenetre fermee.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
