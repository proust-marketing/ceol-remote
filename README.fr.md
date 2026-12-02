# CEOL Remote

Télécommande Apple Raccourcis indépendante pour le Denon CEOL piccolo DRA-N4. Communication HTTP sur le réseau local, sans serveur supplémentaire ni abonnement. Projet non affilié à Denon ou Apple.

## Installation sur Mac

Python 3 et Raccourcis sont nécessaires.

1. Sur la page du dépôt GitHub, sélectionner **Code → Download ZIP**.
2. Décompresser l'archive ZIP et ouvrir le dossier du projet extrait dans le Finder.
3. Ouvrir le Terminal dans le dossier contenant `configure.py`. Pour cela, ouvrir le Terminal, saisir `cd ` (avec l'espace final), faire glisser ce dossier depuis le Finder dans la fenêtre du Terminal, puis appuyer sur Entrée.
4. Retrouver l'adresse IPv4 privée de l'amplificateur dans ses réglages réseau ou dans la liste des appareils connectés au routeur ou à la box Internet. L'appareil qui exécute le raccourci doit pouvoir joindre l'amplificateur sur le réseau local.

Depuis le dossier du projet, exécuter les trois commandes suivantes dans l'ordre :

```sh
python3 configure.py
shortcuts sign --mode anyone --input local/CEOL_Remote_unsigned.shortcut --output local/CEOL_Remote.shortcut
open local/CEOL_Remote.shortcut
```

Saisir l'adresse IPv4 privée de son propre amplificateur lorsque le script de configuration la demande. Les fichiers générés restent destinés à un usage personnel. La signature transmet une copie du raccourci à Apple ; le script de configuration ne communique pas sur le réseau. La synchronisation iCloud est possible si activée. Autoriser l'accès au réseau local, puis tester à faible volume. Ne jamais exposer les ports HTTP ou TCP du Denon sur Internet.

### Changer l'adresse IP de l'amplificateur

Si l'adresse IP de l'amplificateur change, déplacer ou renommer les deux anciens fichiers, `local/CEOL_Remote_unsigned.shortcut` et `local/CEOL_Remote.shortcut`, s'ils existent, avant de relancer les trois commandes ci-dessus. Le script de configuration refuse d'écraser un fichier non signé existant. Générer un nouveau raccourci avec la nouvelle adresse IPv4 privée, le signer, puis l'importer dans Raccourcis. Tous les fichiers générés, y compris les fichiers renommés et les copies de sauvegarde, doivent rester privés et ne jamais être publiés sur GitHub.

## Fonctions

Volume (préréglages limités à 25/60), muet, basses, aigus, balance, Super Dynamic Bass, Source Direct, profils acoustiques, sélection des sources, minuterie, alimentation et lecture XML. La radio Internet et le réveil de veille dépendent de la configuration et de la disponibilité des services.

La version originale à adresse fixe a été importée et plusieurs commandes ont été testées sur un DRA-N4. La variante générique a été vérifiée structurellement, mais son importation et son exécution sur les appareils Apple restent à valider. Tous les menus sont en français. Aucune compatibilité avec un autre modèle n'est garantie.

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
