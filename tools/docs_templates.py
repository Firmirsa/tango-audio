CAT_TITLES = {
    "ambiences": "Ambiances en boucle (stéréo, -16 LUFS)",
    "girl": "La fille (mono, -12 LUFS)",
    "tango": "Tango, le petit chien (mono, -12 LUFS)",
    "enemies": "Les trafiquants (mono, -12 LUFS)",
    "vehicle": "La camionnette (mono, -12 LUFS)",
    "objects": "Objets et environnement (mono, -12 LUFS)",
    "stingers": "Stingers (stéréo, -12 LUFS)",
}

README = """# TANGO — banque de sons

Banque de sons du jeu **TANGO** (Godot 4, 2D, sans dialogues). {n_files} fichiers `.ogg` (Vorbis, 44,1 kHz),
issus de {n_sources} sources **toutes CC0 1.0 / domaine public** (Freesound filtré CC0, Kenney). Détail par fichier : [LICENSES.md](LICENSES.md).

## Utilisation dans Godot

Copier le dossier `audio/` à la racine du projet (`res://audio/`).

- **Boucles** (ambiances, fichiers marqués « boucle ») : dans l'onglet *Import* du fichier `.ogg`, cocher **Loop** puis *Reimport*.
  La boucle est construite par fondu enchaîné à puissance constante : le point de bouclage est le début/fin du fichier, sans coupure.
- **Variantes** `_01`, `_02`… : à tirer au hasard (`AudioStreamRandomizer`) pour éviter la répétition, surtout pour les pas.
- Effets en **mono** → `AudioStreamPlayer2D` (spatialisés). Ambiances et stingers en **stéréo** → `AudioStreamPlayer`.

## Traitement (reproductible)

```bash
pip install requests beautifulsoup4 numpy   # + ffmpeg (avec libvorbis)
python3 tools/build.py                      # télécharge les sources, traite tout, régénère README.md et LICENSES.md
python3 tools/build.py --only tango_bark    # ne reconstruit que les fichiers correspondants
```

- `tools/manifest.json` : liste de tous les fichiers produits (source, extrait, type, description).
- `tools/build.py` : pipeline ffmpeg — extraction du segment (en secondes, ou n-ième événement sonore détecté de façon
  déterministe), passage en 44,1 kHz, mono pour les effets / stéréo pour ambiances et stingers ; **suppression des
  silences** en début et fin d'effet (seuil relatif au pic, + micro-fondus anti-clic) ; mesure EBU R128 puis gain vers
  **-16 LUFS (ambiances)** ou **-12 LUFS (effets)** ; boucles par fondu enchaîné à puissance constante ; encodage Vorbis q6.
- Plafond de crête : -1,5 dBFS avant encodage. Ambiances et boucles passent par un limiteur doux suréchantillonné si besoin.
  Les effets ponctuels ne sont **jamais compressés** : si atteindre -12 LUFS ferait saturer, ils sont normalisés en crête.
  Conséquence voulue : les sons très brefs (pas, clics, disjoncteurs) sont mesurés entre -15 et -30 LUFS (la mesure
  intégrée EBU R128 n'a pas de sens sur 0,1 s et les monter davantage détruirait l'attaque) ; ils sont néanmoins au maximum
  de leur niveau propre. La colonne LUFS du tableau donne la valeur mesurée sur le fichier final.
- Chaque source est re-vérifiée CC0 à chaque téléchargement : le script refuse tout fichier qui ne l'est pas.

Nommage : `categorie_nom_variante.ogg` (préfixes `amb_`, `girl_`, `tango_`, `enemy_`, `vehicle_`, `object_`, `stinger_`).

## Tableau des sons

{tables}

## Sons non trouvés en CC0 (ou seulement partiellement)

Aucun son sous licence douteuse n'a été utilisé. Manques et compromis :

| Besoin | Situation | Piste |
|---|---|---|
| Aboiements de **pinscher** précisément | Pas d'enregistrement CC0 identifié comme pinscher. Remplacé par des petits chiens proches (chihuahua, terrier croisé). | Enregistrer un vrai pinscher (téléphone suffit) et le verser en CC0. |
| **Respiration essoufflée d'une petite fille** | Seulement 2 variantes : une fille (adulte/ado, halètement) et un jeune garçon effrayé. Aucune voix d'enfant fille CC0 satisfaisante. | **Essentiel** : enregistrer une enfant (avec accord parental). |
| **Effort de la fille qui pousse une caisse** (voix) | Seuls des efforts vocaux d'hommes adultes existent en CC0 ; non retenus. Les fichiers `girl_push_crate_*` ne contiennent que le frottement de la caisse. | Enregistrement maison. |
| **Pont en bois qui s'effondre** | Pas de pont en bois en CC0. Remplacé par craquements de bois + effondrement d'une structure en bois / de branches. Superposer `object_bridge_creak_*` puis `object_bridge_collapse_*` + `object_splash_*`. | Composer à partir des couches fournies. |
| **Saut** de la fille | Pas de « saut d'enfant » CC0 propre : une impulsion de pied et des froissements de vêtement. | Suffisant pour un jeu sans voix ; à compléter en enregistrement maison. |
| **Talkie-walkie avec voix** | Volontairement exclu (jeu sans dialogues) ; seulement grésillements, squelch et bips. | — |
| **Stingers « soulagement »** | Très peu de stingers musicaux doux en CC0 : un soupir et un sting au vibraphone. `stinger_relief_02` et `stinger_discovery_02` font ~3 s (2,7–2,9 s, queue de réverbération naturelle comprise), un peu sous la cible de 3–8 s. | Faire composer 2-3 stingers par le compositeur du jeu. |
| **Aboiements de gros chien agressif** | Trouvés, mais un seul fichier de grognement continu (`enemy_bigdog_angry_01`) contient de la saturation (micro trop proche, signalé par l'auteur). | — |
| Sonniss GDC bundles | Non utilisés : licence royalty-free mais **pas CC0**, et elle interdit la redistribution des sons bruts dans un dépôt. | Utilisables directement dans le projet Godot privé si besoin. |

## Limites connues

- Les sons Freesound proviennent de la **prévisualisation HQ publique** (Ogg ~192 kb/s, 44,1 kHz) : les fichiers originaux
  WAV exigent une connexion OAuth à un compte Freesound. Qualité suffisante pour un jeu ; pour repartir des originaux,
  télécharger les WAV aux URL de LICENSES.md et remplacer les fichiers de `.cache/freesound/`.
- Sélection faite sur métadonnées (titre, description, tags, analyse du signal), **sans écoute humaine** : une écoute de
  validation est recommandée, en particulier pour les ambiances (voix ou voitures ponctuelles possibles dans les
  enregistrements de terrain) — il suffit alors de changer `start`/`end` dans `tools/manifest.json` et de relancer le build.
"""

LICENSES = """# Licences

Tous les fichiers de `audio/` sont dérivés **exclusivement** de sons placés sous
[Creative Commons Zero 1.0 (CC0)](https://creativecommons.org/publicdomain/zero/1.0/) — domaine public, usage commercial
autorisé, attribution non requise (les auteurs sont néanmoins crédités ci-dessous). {n_sources} sources au total.

Le script `tools/build.py` refuse automatiquement toute source dont la page n'affiche pas la licence CC0 1.0.
Les modifications apportées (découpe, mixage, normalisation, suppression de silences, mise en boucle, conversion)
sont elles aussi placées sous CC0 1.0.

- **Freesound** : licence lue sur la page de chaque son (URL ci-dessous).
- **Kenney** (packs « Impact Sounds » et « RPG Audio ») : CC0 1.0 indiqué sur la page du pack et dans son `License.txt`.

| Fichier | Source (URL) | Auteur | Licence | Titre original |
|---|---|---|---|---|
{rows}
"""
