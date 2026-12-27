<p align="center">
  <img src="assets/banniere.svg" width="100%" alt="Shin Megami Tensei: Persona — traduction française (PSP)">
</p>

<div align="center">

<!-- badges:debut -->
[![avancement total : 100 % des textes traduits](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/Grimoire-du-Coeur/P1-FR-PSP/main/.github/badge.json)](SUIVI.md)
![licence : CC BY-NC-SA 4.0](https://img.shields.io/badge/licence-CC%20BY--NC--SA%204.0-lightgrey)
[![Discord : Grimoire du Coeur](https://img.shields.io/badge/discord-Grimoire%20du%20C%C5%93ur-5865F2?logo=discord&logoColor=white)](https://discord.gg/personafr)
[![relecture : 4 % (11 scripts relus sur 284)](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/Grimoire-du-Coeur/P1-FR-PSP/main/.github/badge_relecture.json)](SUIVI.md)

[![dialogues : 100 % traduits (8 560 sur 8 572 textes)](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/Grimoire-du-Coeur/P1-FR-PSP/main/.github/badge_dialogues.json)](SUIVI.md)
[![eboot : 100 % traduits (2 973 sur 2 973 textes)](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/Grimoire-du-Coeur/P1-FR-PSP/main/.github/badge_eboot.json)](SUIVI.md)
[![donjons : 100 % traduits (130 sur 130 textes)](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/Grimoire-du-Coeur/P1-FR-PSP/main/.github/badge_donjons.json)](SUIVI.md)
[![négociations : 100 % traduits (12 487 sur 12 487 textes)](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/Grimoire-du-Coeur/P1-FR-PSP/main/.github/badge_negociations.json)](SUIVI.md)
[![noms : 100 % traduits (439 sur 439 textes)](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/Grimoire-du-Coeur/P1-FR-PSP/main/.github/badge_noms.json)](SUIVI.md)
<!-- badges:fin -->

</div>

**Page du projet : [personalegrimoireducoeur.fr/p1](https://personalegrimoireducoeur.fr/p1/)**

<img src="assets/persona-psp.jpg" align="right" width="220" alt="Shin Megami Tensei: Persona (PSP)">

**Traduction française de *Shin Megami Tensei: Persona*** (PSP, version
américaine `ULUS-10432`). Le jeu n'est jamais sorti en français ; ce projet
vise une version complète, jouable, et écrite en vrai français — accents
compris.

**Le texte est traduit à 100 %. On cherche maintenant des relecteurs et des
testeurs.** Rien à installer : l'**[outil de relecture](https://grimoire-du-coeur.github.io/p1-relecture/)** ouvre les 284
scripts comme un roman, et vérifie chaque proposition contre les contraintes du
jeu pendant que tu la tapes. Il montre aussi ce qui est déjà relu, pour que
personne ne refasse le travail d'un autre. Ce qui reste à faire, et dans quel
ordre, est écrit dans la [feuille de route](docs/FEUILLE_DE_ROUTE.md).

On travaille avec la communauté du **[Grimoire du Cœur](https://discord.gg/personafr)**,
le Discord francophone des traductions Persona : c'est là qu'on discute d'une
réplique, d'un terme, d'un doute — avant de trancher, et souvent avant
d'ouvrir une issue. Viens dire bonjour.

👉 **[Relire en ligne](https://grimoire-du-coeur.github.io/p1-relecture/)** · **[Comment aider](CONTRIBUTING.md)** · **[Avancement](SUIVI.md)** · **[Feuille de route](docs/FEUILLE_DE_ROUTE.md)** · **[FAQ](docs/FAQ.md)** · **[Discord](https://discord.gg/personafr)**

<br clear="right">

<img src="assets/separateur.svg" width="100%" alt="">

## À quoi ça ressemble

| Anglais d'origine | Français |
|---|---|
| <img src="assets/captures/ouverture-en.png" width="400" alt="citation d'ouverture en anglais"> | <img src="assets/captures/ouverture-fr.png" width="400" alt="citation d'ouverture en français"> |
| <img src="assets/captures/menu-en.png" width="400" alt="menu du titre en anglais"> | <img src="assets/captures/menu-fr.png" width="400" alt="menu du titre en français"> |
| <img src="assets/captures/dialogue-en.png" width="400" alt="dialogue en anglais"> | <img src="assets/captures/dialogue-fr.png" width="400" alt="dialogue en français"> |

> Colonne de gauche : le jeu d'origine. Colonne de droite : la traduction, avec
> le **pack HD** de Ryuubu par-dessus — voir [plus bas](#le-rendu-hd-recommandé).
> La netteté vient de lui ; le français vient de nous.

Les accents ont demandé le plus gros du travail technique : le jeu américain
n'a **aucun glyphe accentué** — les cases correspondantes de sa police sont
vides. Il a fallu les dessiner un par un dans les atlas de textures, puis
régler leurs métriques. Vingt-cinq caractères, validés en jeu.

<p align="center">
  <img src="assets/captures/accents.png" width="700" alt="texte français accentué en jeu">
</p>

<img src="assets/separateur.svg" width="100%" alt="">

## Le rendu HD, recommandé

Un pack de textures haute définition existe pour ce jeu, et **la traduction est
faite pour fonctionner avec**. Ce n'est pas notre travail — c'est celui de
**Ryuubu**, publié sur les forums PPSSPP puis porté sur GameBanana :

**<https://gamebanana.com/mods/309876>** · 207 Mo · 793 textures

Il remplace les polices, l'interface, les cartes de Persona, les portraits, les
cartes du monde, l'interface de combat, les crédits et les mini-jeux du casino.
Nous n'avons pas le droit de le redistribuer : il se télécharge chez lui.

### L'installer avec la traduction

Le pack et la traduction touchent **les mêmes textures** — les trois atlas de
police et quatre écrans. PPSSPP ne lit qu'un seul `textures.ini` par jeu, il
faut donc les fusionner :

```bash
python outils/installer_hd.py --source "<dossier HD UI décompressé>"
```

Le script copie son pack, puis redirige vers nos fichiers français les sept
textures qui nous concernent — celles-ci sont fournies avec le correctif. Les
accents sont recomposés sur ses planches HD : elles sont les nôtres à l'échelle
**×5 exacte**, même grille de 16 colonnes, ce qui rend l'opération possible.

Un fichier français absent laisse la texture anglaise HD en place plutôt que de
pointer vers le vide — vous ne risquez pas de vous retrouver avec un trou à
l'écran.

Dans PPSSPP, **fenêtre fermée** : `Remplacement de textures` **ON**,
`Enregistrement des nouvelles textures` **OFF**.

### Sans le pack HD

La traduction se joue aussi sans lui, en résolution d'origine. Garde quand même
**les textures fournies avec le correctif** et l'option `Remplacement de
textures` : les accents et les images françaises viennent d'elles, pas de l'ISO.

Une PSP ou une PS Vita n'a pas cette option : pour l'instant, la traduction vise
donc **PPSSPP uniquement**.

<img src="assets/separateur.svg" width="100%" alt="">

## Ta première relecture, en cinq minutes

1. Ouvre l'**[outil de relecture](https://grimoire-du-coeur.github.io/p1-relecture/)**
   et choisis le filtre **Pas encore relus**.
2. Lis le script comme un roman. L'anglais s'affiche à la demande.
3. Une réplique à reprendre ? **Proposer** : l'outil vérifie pendant que tu tapes
   que ça tient dans le jeu.
4. **Envoyer** ouvre une issue déjà remplie. Rien à corriger ? Le bouton devient
   **Signaler relu**, et ça compte tout autant.

Tout est détaillé dans **[CONTRIBUTING.md](CONTRIBUTING.md)**. Tu n'as pas
besoin du jeu, ni de savoir coder, ni d'avoir fini le fichier d'un coup.

<img src="assets/separateur.svg" width="100%" alt="">

## Ce qui est ouvert

| | |
|---|---|
| **Dialogues** (`trad/dialogues/`) | 8 572 textes, 104 fichiers — **terminé** le 03/10/2026 ; c'est là que la relecture aide le plus |
| **Menus, écrans et combat** (`trad/eboot/`) | 2 984 textes, 32 fichiers — **terminé** le 20/09/2026 ; relecture bienvenue, surtout sur les lignes marquées « à vérifier en jeu » dans [SUIVI.md](SUIVI.md) |
| **Donjons** (`trad/donjons/`) | 130 textes, 2 fichiers — **terminé** ; relecture bienvenue |
| **Négociations** (`trad/negociations/`) | 12 487 textes, 139 fichiers — **terminé** le 01/10/2026. Ce que les démons répondent quand on leur parle en combat, un dossier par personnalité : 29 voix, du voyou au petit ange. Relecture bienvenue |
| **Noms d'objets, d'armes et de sorts** (`trad/noms/`) | 439 noms, 7 fichiers — **terminé** le 01/10/2026, jour de son ouverture ; relecture bienvenue, c'est de la terminologie qui se voit partout dans les menus |
| Noms de démons, de Personae et sorts signature | **gardés en anglais** : Pixie reste Pixie, Bufu reste Bufu, comme dans toute la série |

Le jeu répète énormément : 17 685 lignes de dialogue pour 8 572 textes
distincts. Trois répliques de l'Arbre Agastya reviennent près de 570 fois
chacune. Tu ne traduis chaque texte **qu'une fois** — la propagation vers
toutes ses occurrences est automatique.

## La suite

- [x] chaîne technique refaite, du JSON jusqu'à l'ISO
- [x] accents dessinés et validés en jeu
- [x] introduction traduite, images de l'écran-titre traduites
- [x] validation automatique des contributions
- [x] menus, écrans, interface de combat et donjons cartographiés, ouverts à
      la traduction — et **terminés**
- [x] négociations extraites, réinjectées et ouvertes à la traduction
- [x] dialogues et négociations traduits à 100 %
- [ ] **la relecture** : tous les dialogues ont déjà été relus face à l'anglais le
      22/12/2026 ([#148](../../pull/148)). Le compteur de [SUIVI.md](SUIVI.md) ne
      compte que les scripts relus avec l'outil, il est donc plus bas
- [ ] **la bêta en jeu**, du début à la fin
- [x] noms d'objets, d'armes, d'armures et de sorts : triés, mesurés et ouverts
      — 238 arbitrages de 2026 repris et accentués
- [ ] retrouver les noms de lieux — le bandeau `1F Empty Classroom` de la
      capture ci-dessus n'apparaît dans aucune extraction : ce texte vit
      ailleurs, et on ne sait pas encore où
- [ ] première version publique du correctif

Pas de date : c'est un projet de loisir. L'avancement réel est dans
[SUIVI.md](SUIVI.md), recalculé à chaque contribution.

## Comment on teste

Les traductions fusionnées ici sont réinjectées dans le jeu par les
mainteneurs, qui publient un correctif `.xdelta` de temps à autre. Tu n'as pas
besoin du jeu pour contribuer, mais si tu l'as :

1. il faut **posséder une copie légale** du jeu ;
2. le correctif s'applique sur l'ISO américaine avec [xdelta](https://www.romhacking.net/utilities/598/) ;
3. les accents demandent l'option **Remplacement de textures** de PPSSPP — la
   marche à suivre accompagne chaque version.

**Aucune ISO n'est distribuée ici, et il n'en sera jamais distribué.**

Quand le correctif sortira, la marche à suivre sera sur [la page du projet](https://personalegrimoireducoeur.fr/p1/), et il pourra aussi
s'appliquer dans [le patcher en ligne](https://personalegrimoireducoeur.fr/patcher/), sans rien installer. Pour régler
PPSSPP, il y a le [guide PPSSPP](https://personalegrimoireducoeur.fr/guide-ppsspp/).

## Structure

```text
trad/dialogues/   l'histoire et les personnages
trad/eboot/       menus, écrans, noms de lieux, tutoriels, interface de combat
trad/donjons/     messages de couloir, portes fermées
trad/negociations/ ce que les démons disent quand on leur parle en combat
docs/             le guide, les règles de style, le dictionnaire
outils/           le validateur, qu'on peut lancer chez soi (Ruby)
SUIVI.md          généré, jamais édité à la main
```

## Remerciements

- **Zenshou** (`@xrize._`) — sa chaîne d'outils et ses réponses sont à
  l'origine de tout ce qui marche ici. Rien de ce projet n'existerait sans lui.
- **GarekMallen** — éditeur PT-BR, table d'accents confirmée par recoupement,
  et une interface française écrite pour nous.
- **Ryuubu** — le pack de textures haute définition, dont vient tout ce que les
  captures de cette page ont de net. Publié sur les forums PPSSPP, porté sur
  [GameBanana](https://gamebanana.com/mods/309876).
- **chenetulipe et l'équipe [P2-IS-FR-PSP](https://github.com/Grimoire-du-Coeur/P2-IS-FR-PSP)** —
  modèle d'organisation.
- **Atlus / SEGA** — ayants droit du jeu.

## Position juridique

Projet de fans, sans but lucratif, sans aucun lien avec Atlus ou SEGA. Aucune
donnée du jeu n'est redistribuée : uniquement un correctif, qui exige de
posséder le jeu. Le script anglais est publié en clair parce que c'est la seule
façon de traduire à plusieurs — c'est un choix assumé. À la première demande
d'un ayant droit, le dépôt est retiré.

L'illustration de couverture et les captures d'écran appartiennent à
Atlus / SEGA ; elles ne sont reproduites qu'à titre d'identification du jeu.
La traduction française, elle, est publiée sous
[CC BY-NC-SA 4.0](LICENSE). Le texte anglais d'origine appartient à Atlus.

## Liens

- [Page du projet](https://personalegrimoireducoeur.fr/p1/)
- [Fiche du jeu](https://personalegrimoireducoeur.fr/jeux/persona-1-psp-fr/)
- [Patcher en ligne](https://personalegrimoireducoeur.fr/patcher/)
- [Guide PPSSPP](https://personalegrimoireducoeur.fr/guide-ppsspp/)
