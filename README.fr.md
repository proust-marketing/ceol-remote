# CEOL Remote

[English version](README.md)

**Redonner une seconde vie au Denon CEOL piccolo DRA-N4.**

CEOL Remote est une télécommande numérique indépendante, gratuite et non commerciale, conçue pour piloter l'amplificateur réseau Denon CEOL piccolo DRA-N4 directement depuis un iPhone ou un Mac grâce à l'application Apple Raccourcis.

Le guide de démarrage rapide d'origine de Denon (page 5) recommandait l'application officielle **Denon Hi-Fi Remote** pour iOS et Android et précisait que l'appareil iOS devait être connecté au même réseau que le CEOL piccolo. Cette application n'est aujourd'hui plus disponible, au moins sur l'App Store français ([fiche archivée de l'application](https://iphoneaddict.fr/apps/divertissement/denon-hi-fi-remote.html)). CEOL Remote vise à lutter contre cette forme d'obsolescence logicielle et à prolonger la durée de vie d'un amplificateur qui peut encore être parfaitement fonctionnel. Il s'agit d'une alternative indépendante pour les fonctions prises en charge, et non d'une reproduction intégrale de l'ancienne application.

### Objectifs du projet

- Remplacer la télécommande physique pour les fonctions prises en charge, notamment lorsqu'elle est perdue, endommagée ou absente.
- Retrouver la possibilité de piloter directement l'amplificateur depuis un iPhone ou un Mac, notamment le volume, les basses, les aigus, la balance, Super Dynamic Bass et Source Direct.
- Consulter les réglages réels et les informations retournées par l'amplificateur, notamment les données d'état au format XML brut.
- Proposer des fonctionnalités complémentaires, notamment des profils acoustiques prédéfinis.
- Réduire la dépendance aux applications et aux services en ligne du constructeur.

### Principe de fonctionnement et prérequis réseau

CEOL Remote exploite les interfaces de communication HTTP déjà intégrées au DRA-N4, sans modification de son firmware. Aucun serveur supplémentaire, aucune API payante et aucun abonnement ne sont nécessaires.

**Le Denon et le Mac ou l'iPhone qui exécute CEOL Remote doivent être connectés au même réseau local (LAN), pouvoir communiquer entre eux et disposer des autorisations nécessaires d'accès au réseau local.** Il n'est pas nécessaire qu'ils utilisent le même type de connexion : le Denon peut être relié par câble Ethernet et l'iPhone en Wi-Fi. Évitez les réseaux Wi-Fi invités qui isolent les appareils et les VPN qui bloquent l'accès local.

Une connexion Internet est nécessaire pour télécharger le projet et effectuer la signature Apple, ainsi que pour la synchronisation iCloud si vous l'utilisez. Les commandes locales ne nécessitent ni connexion Internet ni service cloud pour leur utilisation quotidienne. Une fois le raccourci installé sur l'iPhone, le Mac peut être éteint.

Projet indépendant, non affilié à Denon ou Apple.

## Étape 1 — Préparer votre amplificateur Denon CEOL piccolo

Avant d'ouvrir le Terminal sur votre Mac, effectuez les manipulations suivantes **directement sur le Denon**. La télécommande physique d'origine n'est pas indispensable : les boutons situés sur le panneau supérieur de l'appareil permettent d'ouvrir le menu des réglages et d'y naviguer.

### Connecter l'amplificateur au réseau local

1. Allumez votre Denon CEOL piccolo DRA-N4.
2. Connectez-le à votre box Internet ou à votre routeur, soit par un câble Ethernet branché sur le port NETWORK situé à l'arrière de l'appareil, soit en Wi-Fi. Si le Wi-Fi n'est pas configuré ou ne fonctionne pas, privilégiez une connexion Ethernet. Pour configurer le Wi-Fi, reportez-vous au manuel Denon et aux instructions de configuration rapide.
3. Connectez le Mac et/ou l'iPhone que vous utiliserez au même réseau local. Vérifiez que les appareils connectés sont autorisés à communiquer entre eux.

### Retrouver l'adresse IPv4 privée de l'amplificateur

**Méthode A — Depuis les boutons de l'amplificateur (sans télécommande)**

1. Le Denon étant allumé, appuyez plusieurs fois sur le bouton **SOURCE** (sélection de la source), situé sur le panneau supérieur, pour faire défiler les sources jusqu'à ce que **Réglages** apparaisse sur l'afficheur (**Settings** si l'affichage est en anglais).
2. Appuyez sur la touche directionnelle droite (→) du panneau supérieur pour accéder au menu des réglages.
3. Utilisez les touches directionnelles et la touche ENTER de l'appareil pour accéder à **Réseau → Informations réseau → Adresse IP**.
4. Notez l'adresse IPv4 privée affichée. Elle vous sera demandée ultérieurement par le script de configuration sur votre Mac.

La procédure depuis les boutons de l'appareil, y compris le libellé anglais **Settings**, a été confirmée sur un DRA-N4. Elle ne nécessite pas la télécommande physique d'origine.

**Méthode B — Avec la télécommande d'origine**

1. Le Denon étant allumé, appuyez sur le bouton **SETUP** de la télécommande d'origine.
2. Utilisez les touches directionnelles et ENTER pour accéder à **Réseau → Informations réseau → Adresse IP**.
3. Notez l'adresse IPv4 privée affichée.

**Méthode C — Depuis votre box Internet ou votre routeur**

Si le Denon est déjà connecté au réseau local, vous pouvez également retrouver son adresse sans ouvrir ses réglages :

1. Depuis votre Mac ou votre iPhone, ouvrez l'interface d'administration de votre box Internet ou de votre routeur.
2. Recherchez la liste des appareils connectés ou des baux DHCP.
3. Identifiez l'amplificateur (son nom convivial par défaut est « Denon CEOL piccolo » ; il peut également apparaître sous « Denon DRA-N4 » ou un nom personnalisé).
4. Notez son adresse IPv4 privée.

Voir le [panneau avant et supérieur du Denon](https://manuals.denon.com/DRAN4/EU/en/OKNRSYfpngsplh.php) et le [plan du menu](https://manuals.denon.com/DRAN4/EU/fr/BIAJSYlkyyuhpg.php) dans le manuel officiel.

### Vérifier l'accès au réseau local et la communication avec le Denon

Depuis le Mac ou l'iPhone qui exécutera le raccourci, ouvrez Safari et saisissez `http://<IP-DENON>` dans la barre d'adresse, en remplaçant `<IP-DENON>` par l'adresse IPv4 privée réelle de votre amplificateur (sans les chevrons). Si l'interface Web du Denon s'affiche, la communication HTTP fonctionne. Dans le cas contraire, vérifiez l'adresse, la connexion au réseau et les autorisations. Voir le [contrôle Web Denon](https://manuals.denon.com/DRAN4/EU/fr/OKNRSYcztoyoeq.php).

Autorisez l'accès au réseau local lorsqu'il est demandé. Sur iPhone, vérifiez **Réglages → Confidentialité et sécurité → Réseau local**. Sur Mac, vérifiez **Réglages Système → Confidentialité et sécurité → Réseau local**, sur les versions de macOS disposant de ce réglage. Autorisez Raccourcis et les applications utilisées pour les tests si elles figurent dans la liste. Raccourcis peut également demander l'autorisation de contacter l'amplificateur lors de sa première exécution. Voir le [guide Apple sur l'accès au réseau local](https://support.apple.com/fr-fr/102229).

### Stabiliser l'adresse IP du Denon

Si votre routeur le permet, réservez cette adresse au Denon dans ses réglages DHCP. Laissez le DHCP activé sur l'amplificateur pour que le routeur puisse lui attribuer l'adresse réservée. Ne publiez pas votre configuration réseau privée.

## Étape 2 — Installer CEOL Remote sur Mac

Une fois le Denon connecté au réseau local et son adresse IPv4 privée identifiée, vous pouvez passer à l'installation sur votre Mac.

Python 3 et l'app Raccourcis sont nécessaires sur un Mac. Raccourcis est apparu avec macOS Monterey (12). Les versions minimales de macOS et d'iOS pour ce raccourci restent à vérifier.

1. Sur la page du dépôt GitHub, sélectionnez **Code → Download ZIP**.
2. Décompressez l'archive ZIP et ouvrez le dossier du projet extrait dans le Finder.
3. Ouvrez le Terminal dans le dossier contenant `configure.py`. Pour cela, ouvrez le Terminal, saisissez `cd ` (avec l'espace final), faites glisser ce dossier depuis le Finder dans la fenêtre du Terminal, puis appuyez sur Entrée.

Depuis le dossier du projet, exécutez les trois commandes suivantes dans l'ordre, en attendant que chacune se termine correctement avant de passer à la suivante :

```sh
python3 configure.py
shortcuts sign --mode anyone --input local/CEOL_Remote_unsigned.shortcut --output local/CEOL_Remote.shortcut
open local/CEOL_Remote.shortcut
```

Saisissez l'adresse IPv4 privée de votre amplificateur lorsque le script de configuration la demande (uniquement l'adresse, sans `http://`, port ni chemin). Les fichiers générés restent destinés à un usage personnel. La signature transmet une copie du raccourci à Apple ; le script de configuration ne communique pas sur le réseau. Quand Raccourcis ouvre le fichier signé, confirmez l'importation dans l'app. Autorisez l'accès au réseau local, puis testez à faible volume. Ne jamais exposer les ports HTTP ou TCP du Denon sur Internet.

### Changer l'adresse IP de l'amplificateur

Si l'adresse IP de l'amplificateur change, déplacez ou renommez les deux anciens fichiers, `local/CEOL_Remote_unsigned.shortcut` et `local/CEOL_Remote.shortcut`, s'ils existent, avant de relancer les trois commandes ci-dessus. Le script de configuration refuse d'écraser un fichier non signé existant. Générez un nouveau raccourci avec la nouvelle adresse IPv4 privée, signez-le, puis importez-le dans Raccourcis. Tous les fichiers générés, y compris les fichiers renommés et les copies de sauvegarde, doivent rester privés et ne jamais être publiés sur GitHub.

Après l'importation, repérez le nouveau raccourci par son nom et vérifiez que vous lancez bien cette copie. Sur iPhone, synchronisez ou transférez-la, puis recréez l'icône d'accueil si elle ouvre encore l'ancienne copie.

## Étape 3 — Installer CEOL Remote sur iPhone (facultatif)

1. **Synchronisation iCloud.** Connectez les deux appareils au même compte Apple. Sur le Mac, dans **Raccourcis → Réglages → Général**, activez la synchronisation iCloud. Sur l'iPhone, ouvrez **Réglages → Apps → Raccourcis** (ou **Réglages → Raccourcis** sur les anciennes versions), puis activez la synchronisation iCloud. Dans **Raccourcis → Tous les raccourcis**, attendez que **CEOL Remote** apparaisse avant de le tester. Les modifications et suppressions sont également répercutées par iCloud. Vous pouvez laisser de côté l'option de partage **Copier le lien iCloud**.
2. **Alternative avec AirDrop.** Activez le Wi-Fi et le Bluetooth sur les deux appareils et rapprochez-les. Dans le Finder, sélectionnez `local/CEOL_Remote.shortcut`, puis **Partager → AirDrop**. Acceptez le transfert si nécessaire, ouvrez le fichier signé sur l'iPhone et confirmez l'importation si Raccourcis la propose. Si le fichier arrive dans Fichiers, ouvrez-le depuis cette app. AirDrop effectue un transfert ponctuel. L'importation dépend toujours d'iOS, de Raccourcis et de la signature. Si le fichier ne s'ouvre pas dans Raccourcis, utilisez la synchronisation iCloud après l'avoir importé sur le Mac.
3. **Premier lancement.** Connectez l'iPhone au même réseau local que le Denon, ouvrez le raccourci et autorisez l'accès à l'amplificateur si demandé. Faites un essai à faible volume. Une fois le raccourci installé sur l'iPhone, le Mac peut être éteint. L'iPhone envoie les commandes directement à l'amplificateur.
4. **Icône sur l'écran d'accueil.** Ouvrez l'éditeur du raccourci avec **…**, accédez aux **Détails**, choisissez **Sur l'écran d'accueil**, puis touchez **Ajouter**.

Voir les guides Apple sur la [synchronisation Mac](https://support.apple.com/fr-fr/guide/shortcuts-mac/apdb3a4240b0/mac), la [synchronisation iPhone](https://support.apple.com/fr-fr/guide/shortcuts/apdb3a4240b0/ios), [AirDrop](https://support.apple.com/fr-fr/guide/iphone/iphcd8b9f0af/ios) et [l'écran d'accueil](https://support.apple.com/fr-fr/guide/shortcuts/apd735880972/ios).

## Fonctions

Volume (préréglages limités à 25/60), muet, basses, aigus, balance, Super Dynamic Bass, Source Direct, trois profils acoustiques prédéfinis, sélection des sources, minuterie, alimentation et lecture XML. La radio Internet et le réveil de veille dépendent de la configuration et de la disponibilité des services.

La version originale à adresse fixe a été importée et plusieurs commandes ont été testées sur un DRA-N4. La variante générique a été vérifiée structurellement, mais son importation et son exécution sur les appareils Apple restent à valider. Tous les menus du modèle de raccourci publié sont actuellement en français. Aucune compatibilité avec un autre modèle n'est garantie. Toutes les actions n'ont pas nécessairement été testées.

## Dépannage

| Symptôme | Vérifications |
| --- | --- |
| `python3: command not found` | Installez [Python 3 pour macOS](https://www.python.org/downloads/macos/), rouvrez le Terminal et essayez `python3 --version`. Si Python ne trouve pas `configure.py`, revenez au point 3 de l'étape 2 pour ouvrir le dossier du projet. |
| `shortcuts: command not found` | Vérifiez **À propos de ce Mac** et ouvrez l'app Raccourcis intégrée. La commande exige un macOS équipé de Raccourcis. Si l'app s'ouvre mais que la commande reste introuvable, essayez `/usr/bin/shortcuts help` pour savoir si l'exécutable est installé ou simplement absent du chemin de recherche du Terminal. |
| La signature ou l'importation échoue | Lancez d'abord la génération et vérifiez la présence du fichier non signé. Lancez la signature avec le Mac connecté à Internet pour permettre la validation par Apple. En cas d'échec, lisez le message du Terminal et déplacez tout ancien fichier signé avant de réessayer. Ouvrez uniquement le fichier fraîchement signé. Si Raccourcis le refuse, essayez de l'ouvrir d'abord sur le Mac et relevez le message exact et la version du système. [Guide Apple de la signature](https://support.apple.com/fr-fr/guide/shortcuts-mac/apd455c82f02/mac) |
| `Configuration failed` ou fichier déjà existant | Saisissez uniquement l'IPv4 privée du Denon, sans préfixe, port ni chemin. Si l'erreur indique qu'un fichier existe déjà, déplacez ou renommez les deux fichiers comme indiqué plus haut. Si le script signale une URL inattendue ou un nombre d'actions incorrect, reprenez le script et le modèle issus du même ZIP. |
| Le Denon ne répond pas en HTTP | Allumez le Denon et réglez **Réseau → Contrôle réseau → Allumé** (`Network Control → On` en anglais). Depuis Safari sur l'appareil qui exécutera le raccourci, saisissez `http://<IP-DENON>` en remplaçant le repère par l'IPv4 privée actuelle de l'amplificateur. Si la page Denon ne s'affiche pas, vérifiez l'adresse, la connexion Wi-Fi ou Ethernet, l'isolation éventuelle du réseau invité et tout VPN qui bloque l'accès local. [Contrôle Web Denon](https://manuals.denon.com/DRAN4/EU/fr/OKNRSYcztoyoeq.php) |
| Safari fonctionne mais le raccourci ne communique pas | Lancez-le depuis Raccourcis et autorisez l'accès au Denon si demandé. Vérifiez les réglages de confidentialité du réseau local sur iPhone ou Mac comme indiqué à l'étape 1. Si vous avez refusé une demande dans le raccourci, ouvrez ses **Détails → Confidentialité**, réinitialisez les autorisations si l'option est disponible, puis relancez-le. [Accès au réseau local selon Apple](https://support.apple.com/fr-fr/102229) |
| Les basses ou les aigus ne changent pas | Désactivez **Source Direct** dans le raccourci ou **Source directe** sur le Denon, puis réessayez. Ce mode contourne les réglages de tonalité. [Réglage de la tonalité Denon](https://manuals.denon.com/DRAN4/EU/fr/WBSPSYkbnfqlsc.php) |
| Le Denon répond quand il est allumé mais ne sort pas de veille | Activez **Réseau → Contrôle réseau → Allumé** pour conserver le contrôle en veille. Testez avec le Denon toujours raccordé au secteur. Ce réglage augmente la consommation en veille. [Contrôle réseau Denon](https://manuals.denon.com/DRAN4/EU/fr/BIAJSYjfstbgxu.php) |
| La télécommande ne fonctionne plus après un redémarrage ou un changement de routeur | Consultez l'IP actuelle dans les informations réseau du Denon. Si elle a changé, réservez l'adresse voulue dans le routeur, puis suivez **Changer l'adresse IP de l'amplificateur** ci-dessus et remplacez la copie sur l'iPhone. |
| La radio Internet reste silencieuse ou une station ne se lance pas | Essayez **Radio Internet** directement sur le Denon, puis testez une autre station. Vérifiez la connexion Internet de l'amplificateur et la disponibilité du service. Le raccourci sélectionne l'entrée. La lecture dépend du Denon et du service radio. [Dépannage Denon](https://manuals.denon.com/DRAN4/EU/fr/WBSPSYvfmbykjp.php) |

## Adaptation et validation

Si une modification de `CEOL_Remote.template.plist` change le nombre d'actions HTTP, il faut également ajuster la vérification des 78 actions HTTP dans `configure.py`. La compatibilité avec d'autres modèles Denon reste à vérifier.

Lors de la revue locale, la génération du raccourci et le remplacement de l'hôte dans les 78 actions HTTP ont été vérifiés avec une adresse IPv4 privée fictive. La signature Apple et l'importation de cette version n'ont pas été testées lors de cette revue.

## Confidentialité

Ne publier que les cinq fichiers sources de ce paquet après inspection des changements indexés dans Git. Ne jamais publier local/, les raccourcis personnalisés ou signés, les XML réels, captures ou journaux réseau. Le modèle utilise denon.invalid, un nom réservé qui ne doit pas se résoudre publiquement. Aucune télémétrie n'est intégrée. Le compte GitHub et les métadonnées des commits sont indépendants du contenu des fichiers ; envisager un compte dédié pseudonyme et une adresse GitHub no-reply si l'anonymat est requis.

## Documentation

- [Manuel officiel du Denon DRA-N4](https://manuals.denon.com/DRAN4/EU/FR/)
- [Denon Hi-Fi Remote et prérequis réseau local — manuel officiel](https://manuals.denon.com/DRAN4/EU/fr/OKNRSYjwhpeozu.php)
- [Guide de démarrage rapide d'origine du Denon CEOL piccolo (page 5, installation de l'application ; copie hébergée sur Scribd)](https://fr.scribd.com/document/940584138/Ceol-Piccolo)
- [Recherche indépendante sur l'API du DRA-N4](https://github.com/bansieau/DRA-N4-API)

## Disponibilité

CEOL Remote est disponible gratuitement dans le cadre d'un projet non commercial.

Le dépôt ne comporte actuellement aucune licence explicite. Le dépôt ne précise pas les permissions de réutilisation. Avant de redistribuer le code, de publier une version modifiée ou d'intégrer le code à un autre projet, demandez l'accord du responsable du projet.
