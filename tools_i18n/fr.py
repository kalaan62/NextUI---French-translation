# Format : anglais | français, un couple par ligne ; \n = retour à la ligne
T = r'''
Language|Langue
Language of the interface|Langue de l'interface
Next|Next
Never|Jamais
Off|Non
On|Oui
off|non
Fullscreen|Plein écran
Fit|Ajusté
Fill|Rempli
Snappy|Vif
Comfy|Doux
Text|Texte
Cardinals|Directions
Shapes|Formes
Unlocked First|Débloqués d'abord
Display Order (First)|Ordre d'affichage (début)
Display Order (Last)|Ordre d'affichage (fin)
Won By (Most)|Obtenus (le plus)
Won By (Least)|Obtenus (le moins)
Points (Most)|Points (le plus)
Points (Least)|Points (le moins)
Title (A-Z)|Titre (A-Z)
Title (Z-A)|Titre (Z-A)
Type (Asc)|Type (croissant)
Type (Desc)|Type (décroissant)
Main Color|Couleur principale
The color used to render main UI elements.|Couleur des principaux éléments de l'interface.
Primary Accent Color|Couleur d'accent principale
The color used to highlight important things in the user interface.|Couleur mettant en valeur les éléments importants.
Secondary Accent Color|Couleur d'accent secondaire
A secondary highlight color.|Seconde couleur de mise en valeur.
List Text|Texte des listes
List text color|Couleur du texte des listes
List Text Selected|Texte sélectionné
List selected text color|Couleur du texte sélectionné
Hint info Color|Couleur des aides
Color for button hints and info|Couleur des aides de boutons et des infos
Background Color|Couleur de fond
Background color used when no background image is set.|Couleur de fond utilisée sans image de fond.
Font|Police
The font to render all UI text.|Police de tous les textes de l'interface.
Font style|Style de police
The style to render the UI font (e.g. bold)|Style de la police (par ex. gras)
Normal|Normal
Bold|Gras
Show battery percentage|Pourcentage de batterie
Show battery level as percent in the status pill|Afficher la batterie en % dans la barre d'état
Show menu animations|Animations des menus
Enable or disable menu animations|Activer ou désactiver les animations
Menu transitions|Transitions des menus
Style of animated transition when navigating menus|Style d'animation entre les menus
Game art corner radius|Arrondi des jaquettes
Set the radius for the rounded corners of game art|Rayon des coins arrondis des jaquettes
Game art width|Largeur des jaquettes
Set the percentage of screen width used for game art.\nUI elements might overrule this to avoid clipping.|Part de la largeur d'écran pour les jaquettes.\nL'interface peut la réduire pour éviter les coupures.
Show folder names at root|Noms des dossiers
Show folder names at root directory|Afficher les noms des dossiers à la racine
Show Recents|Afficher les récents
Show "Recently Played" menu entry in game list.|Afficher « Joués récemment » dans la liste.
Show Tools|Afficher les outils
Show "Tools" menu entry in game list.|Afficher « Outils » dans la liste.
Show game art|Afficher les jaquettes
Show game artwork in the main menu|Afficher les jaquettes dans le menu principal
Use folder background for ROMs|Fond du dossier pour les jeux
If enabled, used the emulator background image. Otherwise uses the default.|Utilise le fond de l'émulateur, sinon celui par défaut.
Show Quickswitcher UI|Interface du sélecteur rapide
Show/hide Quickswitcher UI elements.\nWhen hidden, will only draw background images.|Afficher/masquer le sélecteur rapide.\nMasqué : seules les images de fond s'affichent.
Game switcher curtain opacity|Opacité du voile
Show/hide curtain overlay. Helps UI elements to \nstand out when using transparent backgrounds.|Voile du sélecteur de jeux. Améliore la lisibilité\nsur les fonds transparents.
Input prompt style|Style des boutons
Select the style of input prompts.|Choisir le style des boutons affichés.
Reset to defaults|Valeurs par défaut
Resets all options in this menu to their default values.|Réinitialise toutes les options de ce menu.
Appearance|Apparence
Brightness|Luminosité
Display brightness (0 to 10)|Luminosité de l'écran (0 à 10)
Color temperature|Température des couleurs
Color temperature (0 to 40)|Température des couleurs (0 à 40)
Contrast|Contraste
Contrast enhancement (-4 to 5)|Réglage du contraste (-4 à 5)
Saturation|Saturation
Saturation enhancement (-5 to 5)|Réglage de la saturation (-5 à 5)
Exposure|Exposition
Exposure enhancement (-4 to 5)|Réglage de l'exposition (-4 à 5)
White point correction|Correction du point blanc
Corrects the display white point to better match the \nsRGB standard, at the expense of some peak brightness.|Rapproche le blanc de l'écran de la norme sRGB,\nau prix d'un peu de luminosité maximale.
Red gain|Gain rouge
White point correction red channel gain (0 to 200)|Gain du canal rouge (0 à 200)
Green gain|Gain vert
White point correction green channel gain (0 to 200)|Gain du canal vert (0 à 200)
Blue gain|Gain bleu
White point correction blue channel gain (0 to 200)|Gain du canal bleu (0 à 200)
Display|Affichage
Volume|Volume
Speaker volume|Volume du haut-parleur
Muted|Muet
Screen timeout|Extinction de l'écran
Period of inactivity before screen turns off (0-600s)|Inactivité avant extinction de l'écran (0-600 s)
Suspend timeout|Mise en veille
Time before device goes to sleep after screen is off (5-600s)|Délai de veille après extinction (5-600 s)
Haptic feedback|Retour haptique
Enable or disable haptic feedback on certain actions in the OS|Vibration sur certaines actions du système
Default view|Vue au démarrage
The initial view to show on boot|Vue affichée au démarrage
Content List|Liste des jeux
Game Switcher|Sélecteur de jeux
Quick Menu|Menu rapide
Show 24h time format|Format 24 h
Show clock in the 24hrs time format|Afficher l'horloge au format 24 h
Show clock|Afficher l'horloge
Show clock in the status pill|Afficher l'horloge dans la barre d'état
Set time and date automatically|Heure et date automatiques
Automatically adjust system time\nwith NTP (requires internet access)|Règle l'heure par NTP\n(connexion internet requise)
Time zone|Fuseau horaire
Your time zone|Votre fuseau horaire
Save format|Format de sauvegarde
The save format to use.\nMinUI: Game.gba.sav, Retroarch: Game.srm, Generic: Game.sav|Format des sauvegardes.\nMinUI: Jeu.gba.sav, Retroarch: Jeu.srm, Générique: Jeu.sav
MinUI (default)|MinUI (par défaut)
Retroarch (compressed)|Retroarch (compressé)
Retroarch (uncompressed)|Retroarch (non compressé)
Generic|Générique
Save state format|Format des états
The save state format to use. MinUI: Game.st0, \nRetroarch-ish: Game.state.0, Retroarch: Game.state0|Format des états. MinUI: Jeu.st0,\nType Retroarch: Jeu.state.0, Retroarch: Jeu.state0
Retroarch-ish (compressed)|Type Retroarch (compressé)
Retroarch-ish (uncompressed)|Type Retroarch (non compressé)
Use extracted file name|Nom du fichier extrait
Use the extracted file name instead of the archive name.\nOnly applies to cores that do not handle archives natively|Utilise le nom du fichier extrait, pas de l'archive.\nPour les cœurs ne gérant pas les archives.
Safe poweroff|Extinction sécurisée
Bypasses the stock shutdown procedure to avoid the "limbo bug".\nInstructs the PMIC directly to soft disconnect the battery.|Évite le bug des limbes à l'extinction en demandant\nau PMIC de déconnecter la batterie.
Keep awake over USB|Éveillé en USB
Prevent screen-off and sleep while connected to a\ncomputer as a USB device (not just charging).|Empêche la veille quand la console est reliée à un\nordinateur en USB (pas en simple charge).
Fan Speed|Vitesse du ventilateur
Select the fan speed percentage (Quiet/Normal/Performance or 0-100%)|Vitesse du ventilateur (préréglage ou 0-100 %)
Performance|Performance
Quiet|Silencieux
System|Système
Volume when toggled|Volume si activé
Speaker volume (0-20)|Volume du haut-parleur (0-20)
Unchanged|Inchangé
FN switch disables LED|FN coupe les LED
Switch will also disable LEDs|L'interrupteur désactive aussi les LED
Brightness when toggled|Luminosité si activé
Color temperature when toggled|Température si activé
Contrast when toggled|Contraste si activé
Saturation when toggled|Saturation si activé
Exposure when toggled|Exposition si activé
Turbo fire A|Turbo A
Enable turbo fire A|Activer le turbo sur A
Turbo fire B|Turbo B
Enable turbo fire B|Activer le turbo sur B
Turbo fire X|Turbo X
Enable turbo fire X|Activer le turbo sur X
Turbo fire Y|Turbo Y
Enable turbo fire Y|Activer le turbo sur Y
Turbo fire L1|Turbo L1
Enable turbo fire L1|Activer le turbo sur L1
Turbo fire L2|Turbo L2
Enable turbo fire L2|Activer le turbo sur L2
Turbo fire R1|Turbo R1
Enable turbo fire R1|Activer le turbo sur R1
Turbo fire R2|Turbo R2
Enable turbo fire R2|Activer le turbo sur R2
Dpad mode when toggled|Mode croix si activé
Dpad: default. Joystick: Dpad exclusively acts as analog stick.\nBoth: Dpad and Joystick inputs at the same time.|Croix : normal. Joystick : la croix sert de stick.\nLes deux : croix et stick en même temps.
Dpad|Croix
Joystick|Joystick
Both|Les deux
Notifications|Notifications
Save states|Sauvegarde d'état
Show notification when saving game state|Notifier l'enregistrement d'un état
Load states|Chargement d'état
Show notification when loading game state|Notifier le chargement d'un état
Screenshots|Captures d'écran
Show notification when taking a screenshot|Notifier les captures d'écran
Vol / Display Adjustments|Réglages volume / écran
Show overlay for volume, brightness,\nand color temp adjustments|Afficher une jauge pour le volume,\nla luminosité et la température
Duration|Durée
How long notifications stay on screen|Durée d'affichage des notifications
Enter Username|Nom d'utilisateur
Enter Password|Mot de passe
Enable Achievements|Activer les succès
Enable RetroAchievements integration|Activer RetroAchievements
Username|Utilisateur
RetroAchievements username|Nom d'utilisateur RetroAchievements
(not set)|(non défini)
Password|Mot de passe
RetroAchievements password|Mot de passe RetroAchievements
Authenticate|Se connecter
Test credentials and retrieve API token|Vérifier les identifiants et obtenir le jeton
Error: Username and password required|Erreur : identifiant et mot de passe requis
Authenticated as |Connecté : 
Error: |Erreur : 
Status|État
Authentication status|État de la connexion
Authenticated|Connecté
Not authenticated|Non connecté
Show Notifications|Notifications de succès
Show achievement unlock notifications|Notifier les succès débloqués
Show Challenge Indicators|Indicateurs de défi
Show a trophy indicator while a challenge achievement is active|Afficher un trophée pendant un succès de type défi
Notification Duration|Durée des notifications
How long achievement notifications stay on screen|Durée d'affichage des notifications de succès
Progress Duration|Durée de progression
Duration for progress updates (top-left). Off to disable.|Durée de la progression (en haut à gauche).
Achievement Sort Order|Tri des succès
How achievements are sorted in the in-game menu|Ordre des succès dans le menu en jeu
Sync Offline Unlocks|Synchroniser hors ligne
%u pending \u2014 send to RA server|%u en attente : envoyer à RA
No pending unlocks|Aucun succès en attente
Syncing %u achievement%s...\n\n(0/%u)|Synchro de %u succès%.0s...\n\n(0/%u)
Syncing achievements...\n\n(%u/%u)|Synchronisation...\n\n(%u/%u)
Cancelling sync...|Annulation...
Sync cancelled|Synchro annulée
Cancelled: %u of %u synced|Annulé : %u sur %u envoyés
Incomplete: %u synced, retry later|Incomplet : %u envoyés, réessayez
Synced %u achievement%s|%u succès%.0s synchronisés
In-Game|En jeu
Save state notifications|Notifications des sauvegardes
Achievement tracking settings|Réglages du suivi des succès
BusyBox version not found.|Version de BusyBox introuvable.
Stock OS changes detected.\nThis may cause instability or issues.\nIf you experience problems, please consider\nreverting to clean stock firmware.|Système d'origine modifié.\nCela peut causer des problèmes.\nEn cas de souci, pensez à réinstaller\nle firmware d'origine.
About|À propos
NextUI version|Version de NextUI
Platform|Plateforme
Stock OS version|Version du système d'origine
Busybox version|Version de BusyBox
UI customization|Personnaliser l'interface
FN switch|Interrupteur FN
FN switch settings|Réglages de l'interrupteur FN
FN Switch|Interrupteur FN
Assignments|Affectations
Customize button assignments|Affecter des actions aux boutons
In-game settings for MinArch|Réglages en jeu de MinArch
Network|Réseau
Main|Principal
MENU|MENU
SLEEP|VEILLE
BACK|RETOUR
OKAY|OK
Unknown list type|Type de liste inconnu
Empty folder|Dossier vide
Enable/disable WiFi|Activer/désactiver le WiFi
WiFi diagnostics|Diagnostic WiFi
Enable/disable WiFi logging|Journal de diagnostic WiFi
Enabling WiFi...|Activation du WiFi...
Disabling WiFi...|Désactivation du WiFi...
Options|Options
Disconnect|Déconnecter
Disconnect from this network.|Se déconnecter de ce réseau.
Connect|Connecter
Connect to this network.|Se connecter à ce réseau.
Enter WiFi passcode|Saisir la clé WiFi
Enter Wifi passcode|Saisir la clé WiFi
Forget|Oublier
Removes credentials for this network.|Supprime la clé de ce réseau.
Enable/disable Bluetooth|Activer/désactiver le Bluetooth
Bluetooth diagnostics|Diagnostic Bluetooth
Enable/disable Bluetooth logging|Journal de diagnostic Bluetooth
Maximum sampling rate|Fréquence maximale
44100 Hz: better compatibility\n48000 Hz: better quality|44100 Hz : plus compatible\n48000 Hz : meilleure qualité
Enabling Bluetooth...|Activation du Bluetooth...
Disabling Bluetooth...|Désactivation du Bluetooth...
Pair|Appairer
Pair this device.|Appairer cet appareil.
Forget this device.|Oublier cet appareil.
Connect this device.|Connecter cet appareil.
Disconnect this device.|Déconnecter cet appareil.
shift|maj
space|espace
enter|entrée
EXIT|QUITTER
ENTER|VALIDER
APPLY|APPLIQUER
FINE|FIN
COARSE|LARGE
COPY|COPIER
Custom|Personnalisé
Color Palette|Palette de couleurs
Pick a predefined color palette or edit the colors below.|Choisir une palette ou modifier les couleurs ci-dessous.
None|Aucun
 (missing)| (introuvable)
 button| (bouton)
The pak to launch when this button is pressed in the main menu.|Pak lancé par ce bouton dans le menu principal.
Recents|Récents
Recently Played|Joués récemment
Collections|Collections
Games|Jeux
Tools|Outils
Settings|Réglages
Battery|Batterie
Bootlogo|Logo de démarrage
Clock|Horloge
Files|Fichiers
Game Tracker|Temps de jeu
Input|Test des boutons
LedControl|Contrôle des LED
Sleep|Veille
Reboot|Redémarrer
Poweroff|Éteindre
Disc %i|Disque %i
POWER|POWER
OPEN|OUVRIR
REMOVE|RETIRER
RESUME|REPRENDRE
No Preview|Aucun aperçu
No Recents|Aucun jeu récent
INFO|INFOS
OK|OK
Continue|Continuer
Save|Sauvegarder
Load|Charger
Quit|Quitter
Reset|Redémarrer
1 point|1 point
%u points|%u points
Unlocked %B %d %Y, %I:%M%p|Débloqué le %d/%m/%Y à %H:%M
Progress: %s|Progression : %s
Unlocked offline - pending sync|Débloqué hors ligne - synchro en attente
%.2f%% unlock rate|Obtenu par %.2f%%
[Missable]|[Manquable]
[Progression]|[Progression]
[Win Condition]|[Victoire]
Muted - progress notifications silenced|Muet - progression non notifiée
UNMUTE|RÉACTIVER
MUTE|MUET
No achievements found for this game.\n\nThis ROM may need a compatibility patch\nor may not be a supported version.\n\nVisit retroachievements.org to check\nsupported game files.|Aucun succès trouvé pour ce jeu.\n\nCette ROM nécessite peut-être un patch\nou n'est pas une version prise en charge.\n\nConsultez retroachievements.org pour voir\nles fichiers compatibles.
No achievements available for this game.\n\nThis game may not have achievements yet.\n\nVisit retroachievements.org for details.|Aucun succès disponible pour ce jeu.\n\nIl n'en a peut-être pas encore.\n\nDétails sur retroachievements.org.
Failed to load achievements|Échec du chargement des succès
Achievement list not available|Liste des succès indisponible
No achievements found|Aucun succès trouvé
%u/%u unlocked|%u/%u débloqués
%u / %u unlocked|%u / %u débloqués
SHOW ALL|TOUT VOIR
SHOW LOCKED|VERROUILLÉS
Frontend|Affichage
Emulator|Émulateur
Shaders|Shaders
Cheats|Codes de triche
Controls|Commandes
Shortcuts|Raccourcis
Achievements|Succès
Save Changes|Enregistrer les réglages
Screenshot saved|Capture enregistrée
State Saved - Slot %d|État sauvé - Empl. %d
Save Failed - Slot %d|Échec sauvegarde - Empl. %d
State Loaded - Slot %d|État chargé - Empl. %d
Load Failed - Slot %d|Échec chargement - Empl. %d
Empty Slot|Emplacement vide
NONE|AUCUN
None|Aucun
Native|Natif
Aspect|Proportions
Aspect Screen|Prop. écran
Cropped|Recadré
Low|Faible
Medium|Moyen
High|Élevé
Max|Max
1 (best ratio)|1 (meilleur taux)
2 (default)|2 (par défaut)
4 (fast)|4 (rapide)
8 (faster)|8 (plus rapide)
12 (fastest)|12 (maximum)
All|Tous
Top|Haut
Line|Lignes
Grid|Grille
Auto|Auto
Screen|Écran
screen|écran
source|source
relative|relatif
Up|Haut
Down|Bas
Left|Gauche
Right|Droite
UP|HAUT
DOWN|BAS
LEFT|GAUCHE
RIGHT|DROITE
A Button|Bouton A
B Button|Bouton B
X Button|Bouton X
Y Button|Bouton Y
L1 Button|Bouton L1
R1 Button|Bouton R1
L2 Button|Bouton L2
R2 Button|Bouton R2
L3 Button|Bouton L3
R3 Button|Bouton R3
MENU+UP|MENU+HAUT
MENU+DOWN|MENU+BAS
MENU+LEFT|MENU+GAUCHE
MENU+RIGHT|MENU+DROITE
Powersave|Économie
Standard|Standard
Native uses integer scaling. Aspect uses core\nreported aspect ratio. Aspect screen uses screen\naspect ratio. Fullscreen has non-square pixels.\nCropped is integer scaled then cropped.|Natif : mise à l'échelle entière. Proportions :\nratio du cœur. Prop. écran : ratio de l'écran.\nPlein écran : pixels non carrés.\nRecadré : échelle entière puis recadrage.
Native uses integer scaling.\nAspect uses core reported aspect ratio.\nAspect screen uses screen aspect ratio.\nFullscreen has non-square pixels.|Natif : mise à l'échelle entière.\nProportions : ratio du cœur.\nProp. écran : ratio de l'écran.\nPlein écran : pixels non carrés.
Screen Scaling|Mise à l'échelle
Audio Resampling Quality|Qualité du rééchantillonnage
Resampling quality higher takes more CPU|Plus la qualité est élevée, plus le CPU travaille
Ambient Mode|Mode ambiance
Makes your leds follow on screen colors|Les LED suivent les couleurs de l'écran
Screen Effect|Effet d'écran
Grid simulates an LCD grid.\nLine simulates CRT scanlines.\nEffects usually look best at native scaling.|Grille : trame d'un écran LCD.\nLignes : lignes d'un écran cathodique.\nPlus joli en échelle native.
Overlay|Habillage
Choose a custom overlay png from the Overlays folder|Choisir un PNG du dossier Overlays
Offset screen X|Décalage X
Offset X pixels|Décalage horizontal en pixels
Offset screen Y|Décalage Y
Offset Y pixels|Décalage vertical en pixels
Screen Sharpness|Netteté
LINEAR smooths lines, but works better when final image is at higher resolution, so either core that outputs higher resolution or upscaling with shaders|LINEAR lisse les lignes, mais convient mieux aux hautes résolutions (cœur haute résolution ou shaders)
Core Sync|Synchro du cœur
Choose what should be used as a\nreference for the frame rate.\n"Native" uses the emulator frame rate,\n"Screen" uses the frame rate of the screen.|Référence pour la fréquence d'images.\n« Natif » : celle de l'émulateur.\n« Écran » : celle de l'écran.
CPU Speed|Vitesse du CPU
Choose how the CPU scales.\nAuto is recommended for most users.|Gestion de la fréquence du CPU.\nAuto est conseillé dans la plupart des cas.
Debug HUD|Infos de débogage
Show frames per second, cpu load,\nresolution, and scaler information.|Affiche images/s, charge CPU,\nrésolution et mise à l'échelle.
Max FF Speed|Avance rapide max
Fast forward will not exceed the\nselected speed (but may be less\ndepending on game and emulator).|L'avance rapide ne dépassera pas cette vitesse\n(elle peut être moindre selon le jeu\net l'émulateur).
Fast forward audio|Son en avance rapide
Play or mute audio when fast forwarding.|Jouer ou couper le son en avance rapide.
Rewind|Rembobinage
Enable in-memory rewind buffer.\nMust set a shortcut to access rewind during gameplay.\nUses extra CPU and memory.|Active le tampon de rembobinage en mémoire.\nDéfinissez un raccourci pour l'utiliser en jeu.\nConsomme plus de CPU et de mémoire.
Rewind Buffer (MB)|Tampon (Mo)
Memory reserved for rewind snapshots.\nIncrease for longer rewind times.|Mémoire réservée au rembobinage.\nAugmentez-la pour remonter plus loin.
Rewind Interval|Intervalle
Interval between rewind snapshots.\nShorter intervals improve smoothness during rewind,\nbut increase CPU and memory usage.|Intervalle entre deux instantanés.\nPlus court : rembobinage plus fluide,\nmais plus de CPU et de mémoire.
Rewind Compression|Compression
Compress rewind snapshots to save memory at the cost of CPU.|Économise la mémoire au détriment du CPU.
Rewind Compression Speed|Vitesse de compression
LZ4 acceleration used for rewind snapshots.\nLower values compress more but use more CPU.|Accélération LZ4 des instantanés.\nValeur basse : plus compressé, plus de CPU.
Rewind audio|Son au rembobinage
Play or mute audio when rewinding.|Jouer ou couper le son au rembobinage.
Optional Shaders Settings|Réglages des shaders
If shaders have extra settings they will show up in this settings menu|Les réglages propres aux shaders apparaissent ici
Shader / Emulator Settings Preset|Préréglage shaders / émulateur
Load a premade shaders/emulators config.\nTo try out a preset, exit the game without saving settings!|Charge une configuration toute prête.\nPour l'essayer, quittez sans enregistrer !
Number of Shaders|Nombre de shaders
Number of shaders 1 to 3|De 1 à 3 shaders
Shader 1|Shader 1
Shader 1 program to run|Programme du shader 1
Shader 1 Filter|Filtre du shader 1
Method of upscaling, NEAREST or LINEAR|Méthode d'agrandissement, NEAREST ou LINEAR
Shader 1 Source type|Source du shader 1
This will choose resolution source to scale from|Résolution de départ de la mise à l'échelle
Shader 1 Texture Type|Texture du shader 1
Shader 1 Scale|Échelle du shader 1
This will scale images x times,\nscreen scales to screens resolution (can hit performance)|Agrandit l'image x fois ; « écran » vise la\nrésolution de l'écran (peut ralentir)
Shader 2|Shader 2
Shader 2 program to run|Programme du shader 2
Shader 2 Filter|Filtre du shader 2
Shader 2 Source type|Source du shader 2
Shader 2 Texture Type|Texture du shader 2
Shader 2 Scale|Échelle du shader 2
Shader 3|Shader 3
Shader 3 program to run|Programme du shader 3
Shader 3 Filter|Filtre du shader 3
Shader 3 Source type|Source du shader 3
Shader 3 Texture Type|Texture du shader 3
Shader 3 Scale|Échelle du shader 3
Save State|Sauver l'état
Load State|Charger l'état
Reset Game|Redémarrer le jeu
Save & Quit|Sauver et quitter
Cycle Scaling|Changer l'échelle
Cycle Effect|Changer l'effet
Toggle FF|Avance rapide (bascule)
Hold FF|Avance rapide (maintien)
Toggle Rewind|Rembobiner (bascule)
Hold Rewind|Rembobiner (maintien)
Screenshot|Capture d'écran
Toggle Turbo A|Turbo A (bascule)
Toggle Turbo B|Turbo B (bascule)
Toggle Turbo X|Turbo X (bascule)
Toggle Turbo Y|Turbo Y (bascule)
Toggle Turbo L|Turbo L (bascule)
Toggle Turbo L2|Turbo L2 (bascule)
Toggle Turbo R|Turbo R (bascule)
Toggle Turbo R2|Turbo R2 (bascule)
DualShock Toggle Combo|Combinaison DualShock
This category has no options.|Cette catégorie n'a aucune option.
This core has no options.|Ce cœur n'a aucune option.
Press A to set and X to clear.\nSupports single button and MENU+button.|A pour définir, X pour effacer.\nBouton seul ou MENU+bouton.
Controller|Manette
Select the type of controller.|Choisir le type de manette.
Using defaults.|Réglages par défaut.
Using console config.|Réglages de la console.
Using game config.|Réglages du jeu.
Saved for console.|Enregistré pour la console.
Saved for game.|Enregistré pour le jeu.
Restored console defaults.|Réglages console restaurés.
Restored defaults.|Réglages par défaut restaurés.
Save for console|Pour la console
Save for game|Pour ce jeu
Restore defaults|Réglages par défaut
Cheats disabled in Hardcore mode|Triche désactivée en mode Hardcore
No cheat file loaded.\n\n|Aucun fichier de triche chargé.\n\n
No extra settings found|Aucun réglage supplémentaire
No shaders available\n/Shaders folder or shader files not found|Aucun shader disponible\nDossier /Shaders ou fichiers introuvables
Load states disabled in Hardcore mode|Chargement d'état désactivé en Hardcore
Save states disabled in Hardcore mode|Sauvegarde d'état désactivée en Hardcore
%s - %u/%u achievements|%s - %u/%u succès
Achievement Unlocked: %s|Succès débloqué : %s
Leaderboard: %s|Classement : %s
Submitted %s to %s|%s envoyé à %s
Game Mastered!|Jeu maîtrisé !
RA Server Error: %s|Erreur serveur RA : %s
Connecting to RetroAchievements...|Connexion à RetroAchievements...
RetroAchievements: Connection failed|RetroAchievements : échec de connexion
Syncing %u offline achievement%s...|Synchro de %u succès hors ligne%.0s...
Sync incomplete: %u synced, will retry later|Synchro incomplète : %u envoyés, nouvel essai plus tard
Synced %u offline achievement%s|%u succès hors ligne synchronisés%.0s
Sync: %u achievement%s skipped|Synchro : %u succès ignorés%.0s
No achievements found for this game|Aucun succès trouvé pour ce jeu
Home|Accueil
Power|Alim.
BRIGHTNESS|LUMINOSITÉ
COLOR TEMP|TEMPÉRATURE
BRGHT|LUMIN
CLTMP|TEMP
Quicksave created,\npowering off|Sauvegarde rapide faite,\nextinction
Rebooting|Redémarrage
Powering off|Extinction
Quicksave created,\npower off now|Sauvegarde rapide faite,\néteignez maintenant
Power off now|Éteignez maintenant
Token missing in response|Jeton absent de la réponse
Error|Erreur
Invalid credentials|Identifiants invalides
Invalid response format|Réponse invalide
No response received|Aucune réponse reçue
HTTP error %d|Erreur HTTP %d
Empty response|Réponse vide
Username and password required|Identifiant et mot de passe requis
calculating|calcul...
Since Charge: %s|Depuis charge : %s
Current: %s|Actuel : %s
Remaining: %s|Restant : %s
Longest: %s|Record : %s
Battery usage: Last %s|Batterie : %s
16 hours|16 heures
8 hours|8 heures
4 hours|4 heures
SCROLL|DÉFILER
ZOOM|ZOOM
12 HOUR|12 H
24 HOUR|24 H
CANCEL|ANNULER
SET|VALIDER
TOTAL |TOTAL 
  AVERAGE |  MOYENNE 
  # PLAYS |  PARTIES 
Time spent having fun: %s|Temps passé à s'amuser : %s
No presets found in\n%s|Aucun préréglage dans\n%s
Linear|Linéaire
Breathe|Respiration
Interval Breathe|Respiration espacée
Static|Fixe
Blink 1|Clignote 1
Blink 2|Clignote 2
Blink 3|Clignote 3
Rainbow|Arc-en-ciel
Twinkle|Scintillement
Fire|Feu
Glitter|Paillettes
NeonGlow|Néon
Firefly|Luciole
Aurora|Aurore
Reactive|Réactif
Topbar Rainbow|Arc-en-ciel haut
Topbar night|Nuit haut
LR Rainbow|Arc-en-ciel G/D
LR Reactive|Réactif G/D
Unknown|Inconnu
Unable to open settings file for writing|Impossible d'écrire le fichier de réglages
This device has no RGB lights.|Cet appareil n'a pas de LED RVB.
F1 key|Touche F1
F2 key|Touche F2
Top bar|Barre du haut
L&R triggers|Gâchettes G/D
Joysticks|Joysticks
Triggers|Gâchettes
Joystick L|Joystick G
Joystick R|Joystick D
Select light|Lumière
Effect|Effet
Color|Couleur
Speed|Vitesse
Brightness (All Leds)|Luminosité (toutes)
Info brightness (All Leds)|Luminosité info (toutes)
Info brightness|Luminosité info
QUIT|QUITTER
'''
