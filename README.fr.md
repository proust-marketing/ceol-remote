# CEOL Remote

[English version](README.md)

Télécommande Apple Raccourcis indépendante pour le Denon CEOL piccolo DRA-N4. Communication HTTP sur le réseau local, sans serveur supplémentaire ni abonnement. Projet non affilié à Denon ou Apple.

## Installation sur Mac

Python 3 et l’app Raccourcis sont nécessaires sur un Mac. Raccourcis est apparu avec macOS Monterey (12). Les versions minimales de macOS et d’iOS pour ce raccourci restent à vérifier.

1. Sur la page du dépôt GitHub, sélectionner **Code → Download ZIP**.
2. Décompresser l'archive ZIP et ouvrir le dossier du projet extrait dans le Finder.
3. Ouvrir le Terminal dans le dossier contenant `configure.py`. Pour cela, ouvrir le Terminal, saisir `cd ` (avec l'espace final), faire glisser ce dossier depuis le Finder dans la fenêtre du Terminal, puis appuyer sur Entrée.
4. Retrouver l'adresse IPv4 privée de l'amplificateur sous **Réseau → Informations réseau → Adresse IP** sur l’amplificateur ou dans la liste des appareils connectés au routeur ou à la box Internet. L'appareil qui exécute le raccourci doit pouvoir joindre l'amplificateur sur le réseau local.

Si votre routeur le permet, réservez cette adresse au Denon dans les réglages DHCP du routeur. Laissez le DHCP activé sur l’amplificateur pour que le routeur puisse lui attribuer l’adresse réservée.

Depuis le dossier du projet, exécuter les trois commandes suivantes dans l'ordre :

```sh
python3 configure.py
shortcuts sign --mode anyone --input local/CEOL_Remote_unsigned.shortcut --output local/CEOL_Remote.shortcut
open local/CEOL_Remote.shortcut
```

Saisir l'adresse IPv4 privée de son propre amplificateur lorsque le script de configuration la demande. Les fichiers générés restent destinés à un usage personnel. La signature transmet une copie du raccourci à Apple ; le script de configuration ne communique pas sur le réseau. Quand Raccourcis ouvre le fichier signé, confirmez l’importation dans l’app. Autoriser l'accès au réseau local, puis tester à faible volume. Ne jamais exposer les ports HTTP ou TCP du Denon sur Internet.

### Changer l'adresse IP de l'amplificateur

Si l'adresse IP de l'amplificateur change, déplacer ou renommer les deux anciens fichiers, `local/CEOL_Remote_unsigned.shortcut` et `local/CEOL_Remote.shortcut`, s'ils existent, avant de relancer les trois commandes ci-dessus. Le script de configuration refuse d'écraser un fichier non signé existant. Générer un nouveau raccourci avec la nouvelle adresse IPv4 privée, le signer, puis l'importer dans Raccourcis. Tous les fichiers générés, y compris les fichiers renommés et les copies de sauvegarde, doivent rester privés et ne jamais être publiés sur GitHub.

Après l’importation, repérez le nouveau raccourci par son nom et vérifiez que vous lancez bien cette copie. Sur iPhone, synchronisez ou transférez-la, puis recréez l’icône d’accueil si elle ouvre encore l’ancienne copie.

## Installation sur iPhone

1. **Synchronisation iCloud.** Connectez les deux appareils au même compte Apple. Sur le Mac, dans **Raccourcis → Réglages → Général**, activez la synchronisation iCloud. Sur l’iPhone, ouvrez **Réglages → Apps → Raccourcis** (ou **Réglages → Raccourcis** sur les anciennes versions), puis activez la synchronisation iCloud. Dans **Raccourcis → Tous les raccourcis**, attendez que **CEOL Remote** apparaisse avant de le tester. Les modifications et suppressions sont également répercutées par iCloud. Vous pouvez laisser de côté l’option de partage **Copier le lien iCloud**.
2. **Alternative avec AirDrop.** Activez le Wi-Fi et le Bluetooth sur les deux appareils et rapprochez-les. Dans le Finder, sélectionnez `local/CEOL_Remote.shortcut`, puis **Partager → AirDrop**. Acceptez le transfert si nécessaire, ouvrez le fichier signé sur l’iPhone et confirmez l’importation si Raccourcis la propose. Si le fichier arrive dans Fichiers, ouvrez-le depuis cette app. AirDrop effectue un transfert ponctuel. L’importation dépend toujours d’iOS, de Raccourcis et de la signature. Si le fichier ne s’ouvre pas dans Raccourcis, utilisez la synchronisation iCloud après l’avoir importé sur le Mac.
3. **Premier lancement.** Connectez l’iPhone à un réseau Wi-Fi qui peut joindre le Denon, ouvrez le raccourci et autorisez l’accès à l’amplificateur si demandé. Faites un essai à faible volume. Une fois le raccourci installé sur l’iPhone, le Mac peut être éteint. L’iPhone envoie les commandes directement à l’amplificateur.
4. **Icône sur l’écran d’accueil.** Ouvrez l’éditeur du raccourci avec **…**, accédez aux **Détails**, choisissez **Sur l’écran d’accueil**, puis touchez **Ajouter**.

Voir les guides Apple sur la [synchronisation Mac](https://support.apple.com/fr-fr/guide/shortcuts-mac/apdb3a4240b0/mac), la [synchronisation iPhone](https://support.apple.com/fr-fr/guide/shortcuts/apdb3a4240b0/ios), [AirDrop](https://support.apple.com/fr-fr/guide/iphone/iphcd8b9f0af/ios) et [l’écran d’accueil](https://support.apple.com/fr-fr/guide/shortcuts/apd735880972/ios).

## Fonctions

Volume (préréglages limités à 25/60), muet, basses, aigus, balance, Super Dynamic Bass, Source Direct, profils acoustiques, sélection des sources, minuterie, alimentation et lecture XML. La radio Internet et le réveil de veille dépendent de la configuration et de la disponibilité des services.

La version originale à adresse fixe a été importée et plusieurs commandes ont été testées sur un DRA-N4. La variante générique a été vérifiée structurellement, mais son importation et son exécution sur les appareils Apple restent à valider. Tous les menus sont en français. Aucune compatibilité avec un autre modèle n'est garantie.

## Dépannage

| Symptôme | Vérifications |
| --- | --- |
| `python3: command not found` | Installez [Python 3 pour macOS](https://www.python.org/downloads/macos/), rouvrez le Terminal et essayez `python3 --version`. Si Python ne trouve pas `configure.py`, revenez à l’étape 3 de l’installation pour ouvrir le dossier du projet. |
| `shortcuts: command not found` | Vérifiez **À propos de ce Mac** et ouvrez l’app Raccourcis intégrée. La commande exige un macOS équipé de Raccourcis. Si l’app s’ouvre mais que la commande reste introuvable, essayez `/usr/bin/shortcuts help` pour savoir si l’exécutable est installé ou simplement absent du chemin de recherche du Terminal. |
| La signature ou l’importation échoue | Lancez d’abord la génération et vérifiez la présence du fichier non signé. Lancez la signature avec le Mac connecté à Internet pour permettre la validation par Apple. En cas d’échec, lisez le message du Terminal et déplacez tout ancien fichier signé avant de réessayer. Ouvrez uniquement le fichier fraîchement signé. Si Raccourcis le refuse, essayez de l’ouvrir d’abord sur le Mac et relevez le message exact et la version du système. [Guide Apple de la signature](https://support.apple.com/fr-fr/guide/shortcuts-mac/apd455c82f02/mac) |
| `Configuration failed` ou fichier déjà existant | Saisissez uniquement l’IPv4 privée du Denon, sans préfixe, port ni chemin. Si l’erreur indique qu’un fichier existe déjà, déplacez ou renommez les deux fichiers comme indiqué plus haut. Si le script signale une URL inattendue ou un nombre d’actions incorrect, reprenez le script et le modèle issus du même ZIP. |
| Le Denon ne répond pas en HTTP | Allumez le Denon et réglez **Réseau → Contrôle réseau → Allumé** (`Network Control → On` en anglais). Depuis Safari sur l’appareil qui exécutera le raccourci, saisissez `http://<IP-DENON>` en remplaçant le repère par l’IPv4 privée actuelle de l’amplificateur. Si la page Denon ne s’affiche pas, vérifiez l’adresse, la connexion Wi-Fi ou Ethernet, l’isolation éventuelle du réseau invité et tout VPN qui bloque l’accès local. [Contrôle web Denon](https://manuals.denon.com/DRAN4/EU/fr/OKNRSYcztoyoeq.php) |
| Safari fonctionne mais le raccourci ne communique pas | Lancez-le depuis Raccourcis et autorisez l’accès au Denon si demandé. Sur iPhone, vérifiez **Réglages → Confidentialité et sécurité → Réseau local**, puis activez Raccourcis si l’app est listée. Si vous avez refusé une demande dans le raccourci, ouvrez ses **Détails → Confidentialité**, réinitialisez les autorisations si l’option est disponible, puis relancez-le. [Accès au réseau local selon Apple](https://support.apple.com/fr-fr/102229) |
| Les basses ou les aigus ne changent pas | Désactivez **Source Direct** dans le raccourci ou **Source directe** sur le Denon, puis réessayez. Ce mode contourne les réglages de tonalité. [Réglage de la tonalité Denon](https://manuals.denon.com/DRAN4/EU/fr/WBSPSYkbnfqlsc.php) |
| Le Denon répond quand il est allumé mais ne sort pas de veille | Activez **Réseau → Contrôle réseau → Allumé** pour conserver le contrôle en veille. Testez avec le Denon toujours raccordé au secteur. Ce réglage augmente la consommation en veille. [Contrôle réseau Denon](https://manuals.denon.com/DRAN4/EU/fr/BIAJSYjfstbgxu.php) |
| La télécommande ne fonctionne plus après un redémarrage ou un changement de routeur | Consultez l’IP actuelle dans les informations réseau du Denon. Si elle a changé, réservez l’adresse voulue dans le routeur, puis suivez **Changer l’adresse IP de l’amplificateur** ci-dessus et remplacez la copie sur l’iPhone. |
| La radio Internet reste silencieuse ou une station ne se lance pas | Essayez **Radio Internet** directement sur le Denon, puis testez une autre station. Vérifiez la connexion Internet de l’amplificateur et la disponibilité du service. Le raccourci sélectionne l’entrée. La lecture dépend du Denon et du service radio. [Dépannage Denon](https://manuals.denon.com/DRAN4/EU/fr/WBSPSYvfmbykjp.php) |

## Adaptation et validation

Si une modification de `CEOL_Remote.template.plist` change le nombre d'actions HTTP, il faut également ajuster la vérification des 78 actions HTTP dans `configure.py`. La compatibilité avec d'autres modèles Denon reste à vérifier.

Lors de la revue locale, la génération du raccourci et le remplacement de l'hôte dans les 78 actions HTTP ont été vérifiés avec une adresse IPv4 privée fictive. La signature Apple et l'importation de cette version n'ont pas été testés lors de cette revue.

## Confidentialité

Ne publier que les cinq fichiers sources de ce paquet après inspection des changements indexés dans Git. Ne jamais publier local/, les raccourcis personnalisés ou signés, les XML réels, captures ou journaux réseau. Le modèle utilise denon.invalid, un nom réservé qui ne doit pas se résoudre publiquement. Aucune télémétrie n'est intégrée. Le compte GitHub et les métadonnées des commits sont indépendants du contenu des fichiers ; envisager un compte dédié pseudonyme et une adresse GitHub no-reply si l'anonymat est requis.

## Documentation

- Manuel Denon : https://manuals.denon.com/DRAN4/EU/FR/
- Recherche indépendante : https://github.com/bansieau/DRA-N4-API

## Disponibilité

CEOL Remote est disponible gratuitement dans le cadre d’un projet non commercial.

Le dépôt ne comporte actuellement aucune licence explicite. Le dépôt ne précise pas les permissions de réutilisation. Avant de redistribuer le code, de publier une version modifiée ou d’intégrer le code à un autre projet, demandez l’accord du responsable du projet.
