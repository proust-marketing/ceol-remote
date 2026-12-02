# CEOL Remote

Télécommande Apple Raccourcis indépendante pour le Denon CEOL piccolo DRA-N4. Communication HTTP sur le réseau local, sans serveur supplémentaire ni abonnement. Projet non affilié à Denon ou Apple.

## Installation sur Mac

Python 3 et Raccourcis sont nécessaires. Depuis le dossier du projet :

```sh
python3 configure.py
shortcuts sign --mode anyone --input local/CEOL_Remote_unsigned.shortcut --output local/CEOL_Remote.shortcut
open local/CEOL_Remote.shortcut
```

Saisir l'adresse IPv4 privée de son propre amplificateur. Les fichiers générés restent destinés à un usage personnel. La signature transmet une copie du raccourci à Apple ; le script de configuration ne communique pas sur le réseau. La synchronisation iCloud est possible si activée. Autoriser l'accès au réseau local, puis tester à faible volume. Ne jamais exposer les ports HTTP ou TCP du Denon sur Internet.

## Fonctions

Volume (préréglages limités à 25/60), muet, basses, aigus, balance, Super Dynamic Bass, Source Direct, profils acoustiques, sélection des sources, minuterie, alimentation et lecture XML. La radio Internet et le réveil de veille dépendent de la configuration et de la disponibilité des services.

La version originale à adresse fixe a été importée et plusieurs commandes ont été testées sur un DRA-N4. La variante générique a été vérifiée structurellement, mais son importation et son exécution sur les appareils Apple restent à valider. Tous les menus sont en français. Aucune compatibilité avec un autre modèle n'est garantie.

## Confidentialité

Ne publier que les cinq fichiers sources de ce paquet après inspection des changements indexés dans Git. Ne jamais publier local/, les raccourcis personnalisés ou signés, les XML réels, captures ou journaux réseau. Le modèle utilise denon.invalid, un nom réservé qui ne doit pas se résoudre publiquement. Aucune télémétrie n'est intégrée. Le compte GitHub et les métadonnées des commits sont indépendants du contenu des fichiers ; envisager un compte dédié pseudonyme et une adresse GitHub no-reply si l'anonymat est requis.

## Documentation

- Manuel Denon : https://manuals.denon.com/DRAN4/EU/FR/
- Recherche indépendante : https://github.com/bansieau/DRA-N4-API

Licence MIT proposée, à valider avant publication. Paquet de préparation, pas une version publique définitive.
