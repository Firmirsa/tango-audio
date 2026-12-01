# TANGO — banque de sons

Banque de sons du jeu **TANGO** (Godot 4, 2D, sans dialogues). 160 fichiers `.ogg` (Vorbis, 44,1 kHz),
issus de 124 sources **toutes CC0 1.0 / domaine public** (Freesound filtré CC0, Kenney). Détail par fichier : [LICENSES.md](LICENSES.md).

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

### `audio/ambiences/` — Ambiances en boucle (stéréo, -16 LUFS)

| Fichier | Durée | LUFS | Description | Source |
|---|---|---|---|---|
| `amb_park_01.ogg` | 1 min 10.0 s (boucle) | -16.1 | Parc au crépuscule : vent léger dans les roseaux et feuillages, oiseaux | [TRP – « Wind light rustling leaves plants birds bright Tommy Thompson 24-96 180618.wav »](https://freesound.org/people/TRP/sounds/573208/) |
| `amb_park_02.ogg` | 1 min 30.0 s (boucle) | -15.9 | Parc : vent dans les arbres, feuilles mortes, oiseaux épars | [Pjkasinski3 – « Park 09:11 Wind through trees..mp3 »](https://freesound.org/people/Pjkasinski3/sounds/171698/) |
| `amb_park_03.ogg` | 1 min 30.0 s (boucle) | -15.9 | Parc en soirée de printemps, oiseaux, ambiance ouverte | [Colonnades – « Spring Evening Park Ambience »](https://freesound.org/people/Colonnades/sounds/805344/) |
| `amb_street_01.ogg` | 1 min 14.0 s (boucle) | -16.2 | Banlieue la nuit : autoroute lointaine, bourdonnement urbain | [memuse – « california night time suburb ambience distant traffic.wav »](https://freesound.org/people/memuse/sounds/333086/) |
| `amb_street_02.ogg` | 1 min 20.0 s (boucle) | -16.1 | Nuit d'été en ville : climatiseurs, rares voitures au loin | [Artem_Zaitsev – « Summer Night Ambience – Heat, AC Units, Sparse Traffic »](https://freesound.org/people/Artem_Zaitsev/sounds/835896/) |
| `amb_street_03.ogg` | 1 min 30.0 s (boucle) | -16.0 | Ville calme la nuit : bourdonnement lointain du trafic | [softwalls – « XY_City hum_Night_River_ambience.wav »](https://freesound.org/people/softwalls/sounds/385104/) |
| `amb_rain_01.ogg` | 1 min 29.0 s (boucle) | -16.2 | Pluie légère en campagne, sans autre bruit | [jmbphilmes – « Rain light 2 (rural) »](https://freesound.org/people/jmbphilmes/sounds/200273/) |
| `amb_rain_02.ogg` | 1 min 20.0 s (boucle) | -16.1 | Pluie légère | [morsine – « Light rain »](https://freesound.org/people/morsine/sounds/607070/) |
| `amb_rain_03.ogg` | 1 min 30.0 s (boucle) | -16.0 | Pluie légère dans une cour d'immeuble (urbain) | [conleec – « AMB_M_City_Rain_Light.wav »](https://freesound.org/people/conleec/sounds/171980/) |
| `amb_forest_night_01.ogg` | 1 min 12.0 s (boucle) | -16.2 | Forêt la nuit : grillons, insectes | [Dokuta_Gerovv – « amb_forest_night.wav »](https://freesound.org/people/Dokuta_Gerovv/sounds/662095/) |
| `amb_forest_night_02.ogg` | 1 min 30.0 s (boucle) | -16.3 | Nuit venteuse : rafales dans de grands arbres | [170129 – « strong windy night.wav »](https://freesound.org/people/170129/sounds/408266/) |
| `amb_forest_night_03.ogg` | 1 min 16.0 s (boucle) | -15.9 | Brise nocturne en forêt, grillons | [roisin.gleeson – « Night_Breeze_Crickets_Kuipto_Forrest_adelaide_Australia_ambience 01.wav »](https://freesound.org/people/roisin.gleeson/sounds/699141/) |
| `amb_hangar_01.ogg` | 1 min 30.0 s (boucle) | -16.3 | Hangar abandonné : souffle, tôle qui grince | [Kostrava – « abandoned warehouse »](https://freesound.org/people/Kostrava/sounds/240895/) |
| `amb_hangar_02.ogg` | 1 min 15.0 s (boucle) | -16.0 | Hangar : ventilation d'entrepôt + néons qui bourdonnent (mixage) | [leonelmail – « Roomtone Warehouse Fans Vents Large »](https://freesound.org/people/leonelmail/sounds/427861/) + [kyles – « neon tube fluorescent light hum cu2.flac »](https://freesound.org/people/kyles/sounds/454098/) |
| `amb_hangar_03.ogg` | 1 min 15.0 s (boucle) | -16.0 | Hangar : vent dans un entrepôt + néons (mixage) | [matth3wc04 – « Warehouse Ambience (Wind and such).mp3 »](https://freesound.org/people/matth3wc04/sounds/690009/) + [kyles – « neon tube fluorescent light hum cu2.flac »](https://freesound.org/people/kyles/sounds/454098/) |

### `audio/girl/` — La fille (mono, -12 LUFS)

| Fichier | Durée | LUFS | Description | Source |
|---|---|---|---|---|
| `girl_step_grass_01.ogg` | 0.1 s | -29.1 | Pas sur herbe | [Kenney (kenney.nl) – « footstep_grass_000.ogg (pack « impact-sounds ») »](https://kenney.nl/assets/impact-sounds) |
| `girl_step_grass_02.ogg` | 0.1 s | -28.3 | Pas sur herbe | [Kenney (kenney.nl) – « footstep_grass_001.ogg (pack « impact-sounds ») »](https://kenney.nl/assets/impact-sounds) |
| `girl_step_grass_03.ogg` | 0.1 s | -28.8 | Pas sur herbe | [Kenney (kenney.nl) – « footstep_grass_002.ogg (pack « impact-sounds ») »](https://kenney.nl/assets/impact-sounds) |
| `girl_step_grass_04.ogg` | 0.1 s | -29.4 | Pas sur herbe | [Kenney (kenney.nl) – « footstep_grass_003.ogg (pack « impact-sounds ») »](https://kenney.nl/assets/impact-sounds) |
| `girl_step_grass_05.ogg` | 0.1 s | -28.9 | Pas sur herbe | [Kenney (kenney.nl) – « footstep_grass_004.ogg (pack « impact-sounds ») »](https://kenney.nl/assets/impact-sounds) |
| `girl_step_asphalt_01.ogg` | 0.1 s | -29.0 | Pas sur bitume | [Kenney (kenney.nl) – « footstep_concrete_000.ogg (pack « impact-sounds ») »](https://kenney.nl/assets/impact-sounds) |
| `girl_step_asphalt_02.ogg` | 0.1 s | -30.4 | Pas sur bitume | [Kenney (kenney.nl) – « footstep_concrete_001.ogg (pack « impact-sounds ») »](https://kenney.nl/assets/impact-sounds) |
| `girl_step_asphalt_03.ogg` | 0.1 s | -30.5 | Pas sur bitume | [Kenney (kenney.nl) – « footstep_concrete_002.ogg (pack « impact-sounds ») »](https://kenney.nl/assets/impact-sounds) |
| `girl_step_asphalt_04.ogg` | 0.1 s | -29.5 | Pas sur bitume | [Kenney (kenney.nl) – « footstep_concrete_003.ogg (pack « impact-sounds ») »](https://kenney.nl/assets/impact-sounds) |
| `girl_step_asphalt_05.ogg` | 0.1 s | -28.8 | Pas sur bitume | [Kenney (kenney.nl) – « footstep_concrete_004.ogg (pack « impact-sounds ») »](https://kenney.nl/assets/impact-sounds) |
| `girl_step_wood_01.ogg` | 0.2 s | -25.8 | Pas sur bois | [Kenney (kenney.nl) – « footstep_wood_000.ogg (pack « impact-sounds ») »](https://kenney.nl/assets/impact-sounds) |
| `girl_step_wood_02.ogg` | 0.2 s | -24.7 | Pas sur bois | [Kenney (kenney.nl) – « footstep_wood_001.ogg (pack « impact-sounds ») »](https://kenney.nl/assets/impact-sounds) |
| `girl_step_wood_03.ogg` | 0.3 s | -24.4 | Pas sur bois | [Kenney (kenney.nl) – « footstep_wood_002.ogg (pack « impact-sounds ») »](https://kenney.nl/assets/impact-sounds) |
| `girl_step_wood_04.ogg` | 0.3 s | -26.4 | Pas sur bois | [Kenney (kenney.nl) – « footstep_wood_003.ogg (pack « impact-sounds ») »](https://kenney.nl/assets/impact-sounds) |
| `girl_step_wood_05.ogg` | 0.2 s | -24.8 | Pas sur bois | [Kenney (kenney.nl) – « footstep_wood_004.ogg (pack « impact-sounds ») »](https://kenney.nl/assets/impact-sounds) |
| `girl_step_gravel_01.ogg` | 0.2 s | -24.9 | Pas sur gravier | [serøutōnin--deprivəd – « Isolated footstep sounds on gravel // Walking on rough gravel road // 18 takes »](https://freesound.org/people/ser%C3%B8ut%C5%8Dnin--depriv%C9%99d/sounds/854495/) |
| `girl_step_gravel_02.ogg` | 0.2 s | -27.6 | Pas sur gravier | [serøutōnin--deprivəd – « Isolated footstep sounds on gravel // Walking on rough gravel road // 18 takes »](https://freesound.org/people/ser%C3%B8ut%C5%8Dnin--depriv%C9%99d/sounds/854495/) |
| `girl_step_gravel_03.ogg` | 0.3 s | -25.8 | Pas sur gravier | [serøutōnin--deprivəd – « Isolated footstep sounds on gravel // Walking on rough gravel road // 18 takes »](https://freesound.org/people/ser%C3%B8ut%C5%8Dnin--depriv%C9%99d/sounds/854495/) |
| `girl_step_gravel_04.ogg` | 0.5 s | -27.3 | Pas sur gravier | [serøutōnin--deprivəd – « Isolated footstep sounds on gravel // Walking on rough gravel road // 18 takes »](https://freesound.org/people/ser%C3%B8ut%C5%8Dnin--depriv%C9%99d/sounds/854495/) |
| `girl_step_metal_01.ogg` | 3.6 s | -22.9 | Pas sur sol métallique (résonant) | [nate_asdfg – « Footsteps on Metal Floor »](https://freesound.org/people/nate_asdfg/sounds/463811/) |
| `girl_step_metal_02.ogg` | 0.1 s | -24.1 | Pas sur structure métallique | [IENBA – « Footsteps On Metal »](https://freesound.org/people/IENBA/sounds/834029/) |
| `girl_step_metal_03.ogg` | 0.2 s | -25.6 | Pas sur structure métallique | [IENBA – « Footsteps On Metal »](https://freesound.org/people/IENBA/sounds/834029/) |
| `girl_step_metal_04.ogg` | 0.4 s | -25.0 | Pas sur escalier métallique | [IENBA – « Footsteps on Metal »](https://freesound.org/people/IENBA/sounds/698697/) |
| `girl_step_puddle_01.ogg` | 0.6 s | -26.1 | Pas dans une flaque | [patchytherat – « puddle footsteps.wav »](https://freesound.org/people/patchytherat/sounds/531566/) |
| `girl_step_puddle_02.ogg` | 0.7 s | -32.4 | Pas dans une flaque | [patchytherat – « puddle footsteps.wav »](https://freesound.org/people/patchytherat/sounds/531566/) |
| `girl_step_puddle_03.ogg` | 0.5 s | -27.2 | Pas dans une flaque | [patchytherat – « puddle footsteps.wav »](https://freesound.org/people/patchytherat/sounds/531566/) |
| `girl_step_puddle_04.ogg` | 0.4 s | -24.0 | Pas dans une flaque | [ChristopherJngs – « Splashing Footsteps Shallow Water »](https://freesound.org/people/ChristopherJngs/sounds/861369/) |
| `girl_jump_01.ogg` | 0.2 s | -20.8 | Impulsion de saut | [IPaddeh – « Jump_Takeoff.wav »](https://freesound.org/people/IPaddeh/sounds/422868/) |
| `girl_jump_02.ogg` | 0.5 s | -27.3 | Saut : froissement de vêtement | [Kenney (kenney.nl) – « cloth1.ogg (pack « rpg-audio ») »](https://kenney.nl/assets/rpg-audio) |
| `girl_jump_03.ogg` | 0.5 s | -25.2 | Saut : froissement de vêtement | [Kenney (kenney.nl) – « cloth3.ogg (pack « rpg-audio ») »](https://kenney.nl/assets/rpg-audio) |
| `girl_land_01.ogg` | 0.6 s | -27.1 | Atterrissage sur brindilles/sol | [alegemaate – « Human Impact on Ground »](https://freesound.org/people/alegemaate/sounds/364690/) |
| `girl_land_02.ogg` | 0.4 s | -18.9 | Atterrissage sur herbe | [qubodup – « Jump Landing [remix MentalSanityOff's jumping 148796] »](https://freesound.org/people/qubodup/sounds/172960/) |
| `girl_land_03.ogg` | 1.8 s | -22.1 | Atterrissage sur gravier | [EchoCinematics – « Jump Into Gravel.MP3 »](https://freesound.org/people/EchoCinematics/sounds/132901/) |
| `girl_land_04.ogg` | 0.5 s | -22.2 | Atterrissage lourd et sourd | [Kenney (kenney.nl) – « impactSoft_heavy_000.ogg (pack « impact-sounds ») »](https://kenney.nl/assets/impact-sounds) |
| `girl_breath_01.ogg` | 6.6 s | -24.6 | Fille : halètement, souffle court | [tcrocker68 – « Girl_Gasp_Heavy_Breathing.wav »](https://freesound.org/people/tcrocker68/sounds/235586/) |
| `girl_breath_02.ogg` | 11.7 s | -21.9 | Enfant : respiration effrayée, essoufflée | [SpliceSound – « Young boy, frightened breathing.wav »](https://freesound.org/people/SpliceSound/sounds/260186/) |
| `girl_push_crate_01.ogg` | 5.7 s | -18.2 | Caisse en bois traînée au sol | [Black0032 – « Dragging on wood »](https://freesound.org/people/Black0032/sounds/721414/) |
| `girl_push_crate_02.ogg` | 1.4 s | -18.3 | Objet lourd traîné sur béton (entrepôt) | [funkysandwich – « dragging chair on concrete floor, wide room 05 »](https://freesound.org/people/funkysandwich/sounds/871017/) |
| `girl_push_crate_03.ogg` | 1.4 s | -19.9 | Déplacer un objet lourd | [RutgerMuller – « Moving Something Heavy.wav »](https://freesound.org/people/RutgerMuller/sounds/51158/) |
| `girl_push_crate_04.ogg` | 1.2 s | -21.7 | Déplacer un objet lourd | [RutgerMuller – « Moving Something Heavy.wav »](https://freesound.org/people/RutgerMuller/sounds/51158/) |

### `audio/tango/` — Tango, le petit chien (mono, -12 LUFS)

| Fichier | Durée | LUFS | Description | Source |
|---|---|---|---|---|
| `tango_bark_01.ogg` | 1.9 s | -17.8 | Aboiement d'alerte de petit chien | [LittleBigSounds – « LBS_FX DOG Small Alert Bark001.wav »](https://freesound.org/people/LittleBigSounds/sounds/163459/) |
| `tango_bark_02.ogg` | 0.6 s | -20.0 | Aboiement unique, petit chien (terrier croisé) | [haulaway – « single bark - small to medium dog »](https://freesound.org/people/haulaway/sounds/630648/) |
| `tango_bark_03.ogg` | 1.0 s | -12.3 | Aboiement de chihuahua, proche | [TheKingOfGeeks360 – « Dogs - Chihuahua Barking, Close Perspective »](https://freesound.org/people/TheKingOfGeeks360/sounds/842355/) |
| `tango_bark_04.ogg` | 0.9 s | -13.5 | Aboiement de chihuahua, proche | [TheKingOfGeeks360 – « Dogs - Chihuahua Barking, Close Perspective »](https://freesound.org/people/TheKingOfGeeks360/sounds/842355/) |
| `tango_yelp_01.ogg` | 0.6 s | -16.3 | Jappement aigu, petit chien qui pleure | [haulaway – « Small Dog Cry »](https://freesound.org/people/haulaway/sounds/735365/) |
| `tango_yelp_02.ogg` | 0.7 s | -19.7 | Aboiement-jappement de petit chien | [kyles – « bark yelp dog small int.flac »](https://freesound.org/people/kyles/sounds/452180/) |
| `tango_yelp_03.ogg` | 1.5 s | -14.2 | Jappements désespérés de petit chien | [14FPanskaBartakova_Tereza – « 06-Little_dog_yelping.wav »](https://freesound.org/people/14FPanskaBartakova_Tereza/sounds/420197/) |
| `tango_whine_01.ogg` | 1.8 s | -17.5 | Gémissement de petit chien qui réclame | [kyles – « dog small whine wants attention.flac »](https://freesound.org/people/kyles/sounds/455745/) |
| `tango_whine_02.ogg` | 0.7 s | -17.0 | Gémissement de chiot chihuahua | [AustinXYZ – « Chihuahua Puppy Whine »](https://freesound.org/people/AustinXYZ/sounds/350593/) |
| `tango_whine_03.ogg` | 1.1 s | -13.3 | Gémissement de chien | [esperri – « Dog Whine 5.wav »](https://freesound.org/people/esperri/sounds/118970/) |
| `tango_pant_01.ogg` | 9.9 s (boucle) | -12.3 | Halètement de chien (boucle) | [PanFlutist – « dog panting »](https://freesound.org/people/PanFlutist/sounds/724909/) |
| `tango_pant_02.ogg` | 2.0 s | -21.6 | Halètement de chien après une course | [qubodup – « Dog Panting Loop 2 »](https://freesound.org/people/qubodup/sounds/841349/) |
| `tango_pant_03.ogg` | 1.2 s | -18.1 | Halètement de chien, court | [qubodup – « Dog Panting Loop »](https://freesound.org/people/qubodup/sounds/827433/) |
| `tango_paws_run_01.ogg` | 1.4 s | -23.0 | Griffes qui dérapent sur béton, courte course | [luckylittleraven – « dogskitter.wav »](https://freesound.org/people/luckylittleraven/sounds/208654/) |
| `tango_paws_run_02.ogg` | 2.1 s | -30.4 | Chien qui court sur parquet | [15GPanskaBokstefflova_Nicola – « dog_running on wood floor 2.wav »](https://freesound.org/people/15GPanskaBokstefflova_Nicola/sounds/461524/) |
| `tango_paws_run_03.ogg` | 2.1 s | -31.1 | Chien qui court sur carrelage (griffes) | [KenneysGarage – « dog_running »](https://freesound.org/people/KenneysGarage/sounds/754316/) |
| `tango_paws_run_04.ogg` | 4.0 s | -16.2 | Griffes de chiot sur parquet stratifié | [Unknown_Audio – « Puppy Claws 2.wav »](https://freesound.org/people/Unknown_Audio/sounds/386063/) |
| `tango_collar_bell_01.ogg` | 0.3 s | -24.4 | Clochette de collier secouée | [loganzsound – « Cat Collar Bell Shakes Short »](https://freesound.org/people/loganzsound/sounds/874633/) |
| `tango_collar_bell_02.ogg` | 0.3 s | -24.0 | Clochette de collier secouée | [loganzsound – « Cat Collar Bell Shakes Short »](https://freesound.org/people/loganzsound/sounds/874633/) |
| `tango_collar_bell_03.ogg` | 0.5 s | -24.8 | Clochette de collier secouée | [loganzsound – « Cat Collar Bell Shakes Short »](https://freesound.org/people/loganzsound/sounds/874633/) |

### `audio/enemies/` — Les trafiquants (mono, -12 LUFS)

| Fichier | Durée | LUFS | Description | Source |
|---|---|---|---|---|
| `enemy_boots_gravel_01.ogg` | 0.5 s | -26.7 | Grosse botte sur gravier | [kyles – « footsteps boots heavy gravel ext.wav »](https://freesound.org/people/kyles/sounds/452629/) |
| `enemy_boots_gravel_02.ogg` | 0.5 s | -25.5 | Grosse botte sur gravier | [kyles – « footsteps boots heavy gravel ext.wav »](https://freesound.org/people/kyles/sounds/452629/) |
| `enemy_boots_gravel_03.ogg` | 0.5 s | -27.1 | Grosse botte sur gravier | [kyles – « footsteps boots heavy gravel ext.wav »](https://freesound.org/people/kyles/sounds/452629/) |
| `enemy_boots_stone_01.ogg` | 0.1 s | -25.9 | Chaussure de marche lourde sur pierre/béton | [Fission9 – « Hiking Boot Footsteps on Stone »](https://freesound.org/people/Fission9/sounds/521590/) |
| `enemy_boots_stone_02.ogg` | 0.3 s | -28.2 | Chaussure de marche lourde sur pierre/béton | [Fission9 – « Hiking Boot Footsteps on Stone »](https://freesound.org/people/Fission9/sounds/521590/) |
| `enemy_boots_stone_03.ogg` | 0.2 s | -29.2 | Chaussure de marche lourde sur pierre/béton | [Fission9 – « Hiking Boot Footsteps on Stone »](https://freesound.org/people/Fission9/sounds/521590/) |
| `enemy_radio_static_01.ogg` | 2.7 s | -31.1 | Talkie-walkie : rafale de grésillement | [crcavol – « Walkie_Talkie_Static.aif »](https://freesound.org/people/crcavol/sounds/154654/) |
| `enemy_radio_static_02.ogg` | 3.9 s | -31.7 | Talkie-walkie : grésillement pendant une transmission | [SEF7 – « Walkie Talkie radio static »](https://freesound.org/people/SEF7/sounds/701330/) |
| `enemy_radio_static_03.ogg` | 3.3 s | -32.4 | Talkie-walkie : grésillements intermittents | [crcavol – « Walkie_Talkie_Static.aif »](https://freesound.org/people/crcavol/sounds/154654/) |
| `enemy_radio_squelch_01.ogg` | 0.2 s | -19.7 | Talkie-walkie : fin de transmission (squelch) | [JovianSounds – « Radio Sign Off / Squelch »](https://freesound.org/people/JovianSounds/sounds/524205/) |
| `enemy_radio_squelch_02.ogg` | 0.4 s | -21.7 | Talkie-walkie : relâchement du bouton | [LukaCafuka – « Walkie-talkie end of transmission »](https://freesound.org/people/LukaCafuka/sounds/760245/) |
| `enemy_radio_squelch_03.ogg` | 0.2 s | -11.9 | Talkie-walkie : bip « roger » + coupure | [bruce965 – « Walkie Talkie - Roger Beep »](https://freesound.org/people/bruce965/sounds/321906/) |
| `enemy_bigdog_bark_01.ogg` | 0.6 s | -14.9 | Gros chien (saint-bernard) : aboiement | [Primitv094 – « San Bernard dog bark »](https://freesound.org/people/Primitv094/sounds/784914/) |
| `enemy_bigdog_bark_02.ogg` | 0.8 s | -15.8 | Gros chien (saint-bernard) : aboiement | [Primitv094 – « San Bernard dog bark »](https://freesound.org/people/Primitv094/sounds/784914/) |
| `enemy_bigdog_bark_03.ogg` | 1.0 s | -12.0 | Chien agressif : aboiement furieux | [ivolipa – « Dog_Bark_Agressive.wav »](https://freesound.org/people/ivolipa/sounds/332176/) |
| `enemy_bigdog_bark_04.ogg` | 1.5 s | -12.0 | Chien agressif : aboiement | [ivolipa – « Agressive_Dog_Barks.wav »](https://freesound.org/people/ivolipa/sounds/332173/) |
| `enemy_bigdog_growl_01.ogg` | 2.4 s | -12.1 | Chien : aboiement et grognement | [abhisheky948 – « Animal Dog Bark And Growl 01.wav »](https://freesound.org/people/abhisheky948/sounds/625501/) |
| `enemy_bigdog_angry_01.ogg` | 13.3 s | -14.3 | Chien très agressif : grognements et aboiements en continu | [CmdRobot – « Angry Dog »](https://freesound.org/people/CmdRobot/sounds/439535/) |
| `enemy_chain_01.ogg` | 0.6 s | -19.4 | Cliquetis de chaîne | [nettimato – « chain »](https://freesound.org/people/nettimato/sounds/387240/) |
| `enemy_chain_02.ogg` | 0.4 s | -21.6 | Cliquetis de chaîne | [nettimato – « chain »](https://freesound.org/people/nettimato/sounds/387240/) |
| `enemy_chain_03.ogg` | 2.5 s | -18.1 | Chaîne secouée dans les mains | [georgesavic – « Chain rattling »](https://freesound.org/people/georgesavic/sounds/593458/) |
| `enemy_cage_rattle_01.ogg` | 1.0 s | -22.3 | Cage métallique secouée | [Chuksums – « metal_cage_rattle »](https://freesound.org/people/Chuksums/sounds/768294/) |
| `enemy_cage_rattle_02.ogg` | 1.0 s | -27.4 | Cage d'animal qui cliquette | [vestibule-door – « jangling pet cage.wav »](https://freesound.org/people/vestibule-door/sounds/669705/) |
| `enemy_cage_hit_01.ogg` | 2.0 s | -12.5 | Coup sur une cage | [Breviceps – « Hit cage »](https://freesound.org/people/Breviceps/sounds/458963/) |
| `enemy_cage_hit_02.ogg` | 1.3 s | -16.3 | Coup sur une cage | [Breviceps – « Hit cage »](https://freesound.org/people/Breviceps/sounds/458963/) |
| `enemy_cage_latch_01.ogg` | 0.2 s | -22.5 | Loquet métallique (porte de cage) | [Kenney (kenney.nl) – « metalLatch.ogg (pack « rpg-audio ») »](https://kenney.nl/assets/rpg-audio) |

### `audio/vehicle/` — La camionnette (mono, -12 LUFS)

| Fichier | Durée | LUFS | Description | Source |
|---|---|---|---|---|
| `vehicle_van_idle_01.ogg` | 36.0 s (boucle) | -12.5 | Camionnette diesel au ralenti, proche (boucle) | [kyles – « engine idle van diesel exhaust CBC microwave truck back2 close.flac »](https://freesound.org/people/kyles/sounds/637516/) |
| `vehicle_van_idle_02.ogg` | 31.0 s (boucle) | -12.4 | Camionnette diesel au ralenti, à côté (boucle) | [kyles – « engine idle van diesel exhaust CBC microwave truck side4 nearby.flac »](https://freesound.org/people/kyles/sounds/453995/) |
| `vehicle_van_idle_03.ogg` | 20.0 s (boucle) | -12.4 | Ford Transit au ralenti (boucle) | [joeffl – « Van Engine Start then Idle »](https://freesound.org/people/joeffl/sounds/842194/) |
| `vehicle_van_start_01.ogg` | 8.0 s | -23.2 | Ford Transit : portière, démarrage | [joeffl – « Van Engine Start then Idle »](https://freesound.org/people/joeffl/sounds/842194/) |
| `vehicle_van_accel_01.ogg` | 16.0 s | -21.1 | Camion : démarrage et départ | [kyles – « auto truck real start and drive pull away through mud.flac »](https://freesound.org/people/kyles/sounds/637197/) |
| `vehicle_van_accel_02.ogg` | 10.5 s | -20.6 | Véhicule qui accélère depuis l'arrêt | [AndrewAlexander – « car_accelerate.wav »](https://freesound.org/people/AndrewAlexander/sounds/369048/) |
| `vehicle_van_accel_03.ogg` | 10.5 s | -19.4 | Moteur diesel fatigué au ralenti puis départ | [Mihacappy – « bus_idle_pullaway.wav »](https://freesound.org/people/Mihacappy/sounds/875299/) |
| `vehicle_van_pass_01.ogg` | 12.2 s | -20.1 | Petit camion qui passe | [AdrianoAnjos – « small truck passes by »](https://freesound.org/people/AdrianoAnjos/sounds/442528/) |
| `vehicle_van_pass_02.ogg` | 13.7 s | -19.7 | Vieux camion qui passe | [Profispiesser – « BG SaSc Old Truck Pass By.wav »](https://freesound.org/people/Profispiesser/sounds/583278/) |
| `vehicle_van_pass_03.ogg` | 5.4 s | -19.3 | Voiture qui passe sur route mouillée | [Breviceps – « Passing Car (Wet road) »](https://freesound.org/people/Breviceps/sounds/462862/) |
| `vehicle_door_slide_close_01.ogg` | 1.9 s | -22.5 | Ford Transit : porte latérale coulissante qui claque | [Sadiquecat – « Ford 115 T350 - Side door sliding shut (from interrior) »](https://freesound.org/people/Sadiquecat/sounds/819037/) |
| `vehicle_door_slide_open_01.ogg` | 3.0 s | -20.8 | Ford Transit : ouverture porte latérale | [Sadiquecat – « Ford 115 T350 - Side door opening »](https://freesound.org/people/Sadiquecat/sounds/819036/) |
| `vehicle_door_slam_01.ogg` | 0.1 s | -23.3 | Portière qui claque | [mandymatz – « Car Door Slam »](https://freesound.org/people/mandymatz/sounds/424031/) |
| `vehicle_door_slam_02.ogg` | 0.3 s | -20.3 | Portière qui claque, sourd | [BlondPanda – « Car_Door_Closing_Dull_04 »](https://freesound.org/people/BlondPanda/sounds/778421/) |
| `vehicle_door_slam_03.ogg` | 3.1 s | -24.1 | Portière qui claque, de l'autre côté de la rue | [Sadiquecat – « Closing car door from the other side of the street »](https://freesound.org/people/Sadiquecat/sounds/832395/) |
| `vehicle_brake_01.ogg` | 1.1 s | -15.3 | Camionnette : freinage et dérapage sur gravier | [kyles – « auto car or van stop brake skid gravel short.flac »](https://freesound.org/people/kyles/sounds/637161/) |
| `vehicle_brake_02.ogg` | 4.9 s | -20.1 | Décélération jusqu'à l'arrêt | [AndrewAlexander – « car_decel_to_stop.wav »](https://freesound.org/people/AndrewAlexander/sounds/369052/) |
| `vehicle_brake_03.ogg` | 5.0 s | -28.0 | Freins qui crissent à basse vitesse | [Jupo_22 – « slow_moving_car_wintertyres_braking »](https://freesound.org/people/Jupo_22/sounds/839068/) |

### `audio/objects/` — Objets et environnement (mono, -12 LUFS)

| Fichier | Durée | LUFS | Description | Source |
|---|---|---|---|---|
| `object_streetlight_buzz_01.ogg` | 19.0 s (boucle) | -12.0 | Ampoule extérieure qui bourdonne (boucle) | [Nox_Sound – « Foley_Mechanism_Light_Buzz_Short_Loop_Mono_DR05.wav »](https://freesound.org/people/Nox_Sound/sounds/553075/) |
| `object_streetlight_buzz_02.ogg` | 28.5 s (boucle) | -13.2 | Néon qui grésille et clignote (boucle) | [LudwigMueller – « FXLM neon lights flicker bathroom.wav »](https://freesound.org/people/LudwigMueller/sounds/202612/) |
| `object_streetlight_flicker_01.ogg` | 10.0 s | -15.7 | Néon défectueux : starter qui claque puis bourdonnement | [EverydaySounds – « Faulty Fluorescent Light Starter & Hum.wav »](https://freesound.org/people/EverydaySounds/sounds/125064/) |
| `object_breaker_01.ogg` | 0.9 s | -20.2 | Gros disjoncteur industriel | [EchoCinematics – « Kill Switch (Large Breaker Switch) .WAV »](https://freesound.org/people/EchoCinematics/sounds/131599/) |
| `object_breaker_02.ogg` | 0.5 s | -24.4 | Disjoncteur unipolaire | [sribubba – « Circuit Breaker 1 SP.wav »](https://freesound.org/people/sribubba/sounds/130152/) |
| `object_breaker_03.ogg` | 0.4 s | -22.8 | Disjoncteur bipolaire | [sribubba – « Circuit Breaker 3 DP.wav »](https://freesound.org/people/sribubba/sounds/130154/) |
| `object_alarm_siren_01.ogg` | 13.9 s (boucle) | -12.0 | Alarme industrielle d'évacuation (boucle, 10 cycles) | [Latranz – « Industrial Alarm »](https://freesound.org/people/Latranz/sounds/520200/) |
| `object_alarm_siren_02.ogg` | 27.7 s | -14.1 | Sirène qui monte, tient et redescend | [craigsmith – « G44-02-Air Raid Siren.wav »](https://freesound.org/people/craigsmith/sounds/438696/) |
| `object_alarm_buzzer_01.ogg` | 2.6 s | -14.5 | Klaxon d'avertissement de pont roulant | [qubodup – « Factory Warning Buzzer »](https://freesound.org/people/qubodup/sounds/832414/) |
| `object_gate_01.ogg` | 2.7 s | -13.5 | Grille métallique qui s'ouvre | [thomasanthony321 – « Metal gate opening.WAV »](https://freesound.org/people/thomasanthony321/sounds/682776/) |
| `object_gate_02.ogg` | 4.5 s | -15.1 | Grand portail métallique rouillé : grincement, cliquetis | [kyles – « gate big rusty metal door garage open heavy creak rattle.flac »](https://freesound.org/people/kyles/sounds/637583/) |
| `object_gate_03.ogg` | 1.2 s | -21.1 | Portail en fer qui se ferme | [launemax – « Open and Close an iron gate »](https://freesound.org/people/launemax/sounds/274767/) |
| `object_fence_rattle_01.ogg` | 4.2 s | -23.2 | Grillage secoué | [Starvolt – « Fence Rattle 1 Front.wav »](https://freesound.org/people/Starvolt/sounds/189220/) |
| `object_metal_creak_01.ogg` | 3.1 s | -18.5 | Long grincement métallique (tôle) | [LoafDV – « Long Metal Creak »](https://freesound.org/people/LoafDV/sounds/238289/) |
| `object_metal_creak_02.ogg` | 3.1 s | -24.2 | Grincement de métal | [ingudios – « Metal Creak 4.wav »](https://freesound.org/people/ingudios/sounds/119468/) |
| `object_metal_creak_03.ogg` | 10.2 s | -14.1 | Long grincement de métal | [AyaDrevis – « Long Metal creaking »](https://freesound.org/people/AyaDrevis/sounds/878048/) |
| `object_lift_run_01.ogg` | 23.0 s (boucle) | -12.2 | Vieux monte-charge en marche (boucle) | [joshs – « 080223-002-freight-elevator.wav »](https://freesound.org/people/joshs/sounds/203392/) |
| `object_lift_run_02.ogg` | 21.0 s (boucle) | -12.3 | Monte-charge rouillé qui descend (boucle) | [XfiXy8 – « Creaky Elevator Descending.wav »](https://freesound.org/people/XfiXy8/sounds/467284/) |
| `object_lift_full_01.ogg` | 34.9 s | -21.3 | Vieux monte-charge : portes, trajet, arrêt | [zaphod1984 – « Freight Elevator »](https://freesound.org/people/zaphod1984/sounds/186731/) |
| `object_bridge_creak_01.ogg` | 2.2 s | -16.8 | Bois qui craque | [Breviceps – « Creaking Wood »](https://freesound.org/people/Breviceps/sounds/456814/) |
| `object_bridge_creak_02.ogg` | 0.7 s | -17.5 | Planche qui craque sous le pas | [Rudmer_Rotteveel – « Wood Creak Single V10 »](https://freesound.org/people/Rudmer_Rotteveel/sounds/506665/) |
| `object_bridge_creak_03.ogg` | 2.5 s | -19.7 | Passerelle qui craque | [flumpytripod – « Creaking Bridge »](https://freesound.org/people/flumpytripod/sounds/828794/) |
| `object_bridge_creak_04.ogg` | 0.6 s | -15.6 | Bois qui craque | [Kenney (kenney.nl) – « creak1.ogg (pack « rpg-audio ») »](https://kenney.nl/assets/rpg-audio) |
| `object_bridge_collapse_01.ogg` | 8.1 s | -14.8 | Effondrement d'une structure en bois | [craigsmith – « R29-04-Crashing Collapse of Wood Building.wav »](https://freesound.org/people/craigsmith/sounds/487142/) |
| `object_bridge_collapse_02.ogg` | 1.8 s | -22.0 | Branches/bois qui s'effondrent | [modusmogulus – « Wood Collapse »](https://freesound.org/people/modusmogulus/sounds/794522/) |
| `object_bridge_collapse_03.ogg` | 7.7 s | -20.7 | Cadre en bois brisé et écrasé | [decadylan – « Destroying Wood Frame »](https://freesound.org/people/decadylan/sounds/825800/) |
| `object_splash_01.ogg` | 1.9 s | -17.2 | Plouf : pierre qui tombe dans l'eau | [petenice – « SPLASH.wav »](https://freesound.org/people/petenice/sounds/9508/) |
| `object_splash_02.ogg` | 2.1 s | -21.8 | Plouf : quelque chose de gros tombe à l'eau | [egomassive – « Splash.ogg »](https://freesound.org/people/egomassive/sounds/536740/) |
| `object_splash_03.ogg` | 2.8 s | -17.5 | Plouf : corps qui tombe dans l'eau | [genel – « splash_1.wav »](https://freesound.org/people/genel/sounds/482953/) |
| `object_stream_01.ogg` | 31.0 s (boucle) | -12.4 | Petit ruisseau, éclaboussures détaillées (boucle) | [kyles – « river small brook stream with rolling splashy good detail.flac »](https://freesound.org/people/kyles/sounds/454155/) |
| `object_stream_02.ogg` | 31.0 s (boucle) | -12.5 | Ruisseau qui gargouille (boucle) | [Garuda1982 – « natural brook gurgling »](https://freesound.org/people/Garuda1982/sounds/639128/) |
| `object_stream_03.ogg` | 31.0 s (boucle) | -12.5 | Ruisseau qui coule (boucle) | [dannydandanshababaloo – « Kedron Brook Running Stream.wav »](https://freesound.org/people/dannydandanshababaloo/sounds/593183/) |

### `audio/stingers/` — Stingers (stéréo, -12 LUFS)

| Fichier | Durée | LUFS | Description | Source |
|---|---|---|---|---|
| `stinger_tension_01.ogg` | 3.2 s | -16.6 | Tension montante : riser | [SoundEffectsForAll – « Simple Riser »](https://freesound.org/people/SoundEffectsForAll/sounds/840719/) |
| `stinger_tension_02.ogg` | 3.5 s | -17.8 | Tension montante : crescendo sombre | [nomiqbomi – « Dark Crescendo 3 »](https://freesound.org/people/nomiqbomi/sounds/578577/) |
| `stinger_tension_03.ogg` | 7.8 s | -12.0 | Tension montante : texture oppressante | [DAN2008 – « Psychopathic Tension »](https://freesound.org/people/DAN2008/sounds/844804/) |
| `stinger_tension_04.ogg` | 8.0 s | -17.8 | Tension : cordes inquiétantes | [jdagenet – « Suspense_Strings_001.wav »](https://freesound.org/people/jdagenet/sounds/196002/) |
| `stinger_discovery_01.ogg` | 7.1 s | -12.7 | Frisson de découverte : cordes pincées | [zombieallen – « Plucked Horror Stinger »](https://freesound.org/people/zombieallen/sounds/725225/) |
| `stinger_discovery_02.ogg` | 2.7 s | -16.0 | Frisson de découverte : sting étrange et doux | [nomiqbomi – « Spooky Sting »](https://freesound.org/people/nomiqbomi/sounds/578370/) |
| `stinger_discovery_03.ogg` | 4.1 s | -18.0 | Frisson de découverte : impact sombre réverbéré | [xkeril – « Hit reverb (dark) »](https://freesound.org/people/xkeril/sounds/701308/) |
| `stinger_relief_01.ogg` | 6.0 s | -17.3 | Soulagement : long soupir | [AgusIvan – « Relief sigh »](https://freesound.org/people/AgusIvan/sounds/724232/) |
| `stinger_relief_02.ogg` | 2.9 s | -17.8 | Soulagement : sting doux au vibraphone | [nomiqbomi – « Vibraphone Sting »](https://freesound.org/people/nomiqbomi/sounds/578406/) |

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
