#!/usr/bin/env python3
"""Les controleurs de outils/ rendent-ils le bon verdict ?

    python -m unittest discover -s outils/tests -v      (depuis la racine du depot)

De tout petits fichiers dont on connait la reponse d'avance, et le code de
sortie attendu pour chacun. Les cas de check_trad.rb demandent Ruby : sans
lui ils sont sautes sur un poste, et exiges en CI, ou il est installe.
"""

import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ICI = Path(__file__).resolve().parent
OUTILS = ICI.parent
DEPOT = OUTILS.parent
CAS = ICI / "fixtures"
RUBY = shutil.which("ruby")
EN_CI = bool(os.environ.get("CI"))


def lancer(commande):
    """Lance la commande depuis la racine du depot : (code de sortie, stdout + stderr)."""
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    p = subprocess.run(
        [str(c) for c in commande],
        cwd=DEPOT,
        env=env,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    return p.returncode, p.stdout + p.stderr


class Verdict(unittest.TestCase):
    def verdict(self, commande, code, *marqueurs):
        rc, sortie = lancer(commande)
        self.assertEqual(rc, code, sortie)
        self.assertNotIn("Traceback", sortie)
        for m in marqueurs:
            self.assertIn(m, sortie)

    def python(self, outil, *args):
        return [sys.executable, OUTILS / outil, *args]


class LargeurPixels(Verdict):
    def largeur(self, cas, *args):
        return self.python("largeur_pixels.py", "--racine", CAS / "largeur" / cas, "--zone", "dialogues", *args)

    def test_tient(self):
        self.verdict(self.largeur("tient"), 0, "table derivee", "0 au-dela de")

    def test_deborde(self):
        self.verdict(self.largeur("deborde"), 1, "1 au-dela de")

    def test_marge(self):
        self.verdict(self.largeur("deborde", "--marge", "500"), 0, "0 au-dela de")


class RelireFautes(Verdict):
    def fautes(self, cas, tolerances):
        return self.python(
            "relire_fautes.py",
            "--racine", CAS / "fautes" / cas,
            "--rare", "1",
            "--frequent", "2",
            "--tolerances", CAS / "fautes" / tolerances,
        )  # fmt: skip

    def test_propre(self):
        self.verdict(self.fautes("propre", "sans_tolerance.json"), 0, "rien a signaler")

    def test_typo(self):
        self.verdict(self.fautes("typo", "sans_tolerance.json"), 1, "[TYPO]", "enfnats")

    def test_doublon(self):
        self.verdict(self.fautes("doublon", "sans_tolerance.json"), 1, "[DOUBLON]")

    def test_typographie(self):
        self.verdict(self.fautes("typographie", "sans_tolerance.json"), 1, "[TYPOGRAPHIE]")

    def test_typo_toleree(self):
        self.verdict(self.fautes("typo", "tolere_typo.json"), 0, "rien a signaler")


class CoherenceNoms(Verdict):
    def noms(self, cas, *args):
        return self.python("coherence_noms.py", "--racine", CAS / "noms" / cas, *args)

    def test_coherent(self):
        self.verdict(self.noms("coherent"), 0, "aucun nom contredit")

    def test_variante(self):
        self.verdict(self.noms("variante"), 1, "[NOM-VARIANTE]")

    def test_variante_toleree(self):
        self.verdict(
            self.noms("variante", "--tolerances", CAS / "noms" / "tolerances.json"),
            0,
            "aucun nom contredit",
        )

    def test_racine_absente(self):
        self.verdict(self.noms("absent"), 2, "introuvable")


@unittest.skipUnless(RUBY or EN_CI, "ruby absent : cas de check_trad.rb sautes")
class CheckTrad(Verdict):
    def setUp(self):
        self.assertIsNotNone(RUBY, "ruby introuvable alors que la CI l'installe")

    def check(self, *args):
        return [RUBY, OUTILS / "check_trad.rb", *args]

    def test_valide(self):
        self.verdict(self.check(CAS / "check_trad" / "valide" / "dialogues" / "CAS.json"), 0, "1/1 traduites")

    def test_structure(self):
        self.verdict(self.check(CAS / "check_trad" / "structure" / "dialogues" / "CAS.json"), 1, "[STRUCTURE]")

    def test_largeur(self):
        self.verdict(self.check(CAS / "check_trad" / "largeur" / "dialogues" / "CAS.json"), 1, "[LARGEUR]")

    def test_case(self):
        # « Non. » pousserait « Oui. » d'une case : le jeu lirait « ui. ».
        self.verdict(self.check(CAS / "check_trad" / "case" / "eboot" / "CAS.json"), 1, "[CASE]")

    def test_json_casse(self):
        with tempfile.TemporaryDirectory() as tmp:
            fichier = Path(tmp) / "dialogues" / "CAS.json"
            fichier.parent.mkdir()
            fichier.write_text('[{"id": "TEST:000:0000", "en": "x", "fr": "y"},]\n', encoding="utf-8")
            self.verdict(self.check(fichier), 1, "[JSON]")

    def test_sans_argument(self):
        self.verdict(self.check(), 2, "usage")


if __name__ == "__main__":
    unittest.main()
