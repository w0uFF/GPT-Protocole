# Installation — Protocole de développement v1.3 (français)

[Accueil](../README.md) · [English](SETUP.en.md) · [Protocole](../protocol/DEVELOPMENT_PROTOCOL.fr.md) · [Prompt de démarrage](../protocol/START_PROMPT.fr.md)

[Voir la vidéo de démarrage](https://www.youtube.com/watch?v=GZ_GVixeCqg&t=129s) (en anglais, avec sous-titres) pour découvrir les deux méthodes d’installation.

## 1. Choisir une seule méthode d’installation

### Recommandé : Agent Skill

Utilisez le [Skill](../skills/ai-development-protocol/SKILL.md) si votre application prend en charge le [standard ouvert Agent Skills](https://agentskills.io/), la découverte de skills locaux et leurs références Markdown intégrées. Le Skill est facultatif et contient le même protocole v1.3.0 dans les deux langues ; il charge uniquement la référence appropriée. Aucun serveur MCP, service payant ni intégration propre à un modèle n’est requis.

Téléchargez le [ZIP du Skill autonome](https://raw.githubusercontent.com/w0uFF/AI-Development-Protocol/main/downloads/AI-Development-Protocol-Skill.zip) et extrayez le dossier complet `ai-development-protocol/`. Copiez ce dossier, avec `SKILL.md`, `references/` et `LICENSE`, à l’emplacement pris en charge par votre client :

| Client | Emplacement du skill dans le projet |
| --- | --- |
| [Codex](https://developers.openai.com/codex/skills) | `.agents/skills/ai-development-protocol/` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/ai-development-protocol/` |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | `.agents/skills/ai-development-protocol/` ou `.gemini/skills/ai-development-protocol/` |

Activez-le explicitement si nécessaire : `$ai-development-protocol` dans Codex, `/ai-development-protocol` dans Claude Code, ou utilisez le sélecteur/la liste des skills de votre client (p. ex. `/skills list` dans Gemini CLI). Demandez-lui de suivre l’AI Development Protocol et décrivez votre projet. La prise en charge sur desktop/IDE et web varie selon le client et sa version ; vérifiez que votre application détecte bien le Skill et peut lire ses références intégrées. Sinon, utilisez la méthode Markdown ci-dessous. Installer les deux est inutile.

### Alternative : fichier Markdown unique

Téléchargez le [fichier Markdown français de la release v1.3.0](https://github.com/w0uFF/AI-Development-Protocol/releases/download/v1.3.0/DEVELOPMENT_PROTOCOL.fr.md) pour utiliser la version publiée. Aucune prise en charge des skills n’est nécessaire. Suivez les instructions correspondant à votre cas ci-dessous.

### Projets ChatGPT / Projets Claude

Créer ou ouvrir le bon Projet. Ajouter le fichier Markdown à ses sources/connaissances ; si disponible, ajouter des instructions de projet demandant à l'assistant de lire le protocole et le AGENTS.md du dépôt avant toute modification. Démarrer une conversation dans ce Projet avec le prompt de démarrage. Les fichiers/instructions peuvent ne pas suivre dans d'autres conversations ; vérifier l'accès.

### Agents autonomes / asynchrones (p. ex. OpenAI Dot)

Fournir l'accès au protocole et au dépôt spécifique. Préciser le niveau, les décisions et le périmètre. Autoriser seulement les outils, runners et destinations nécessaires. Demander des notifications proactives uniquement pour jalons vérifiés, échecs et vrais blocages. Inspecter les résultats avant d'approuver une action externe ou publique. Exécution en arrière-plan et notifications dépendent du client.

### Agents CLI / IDE (Codex, Cursor, Claude Code, etc.)

Placer le protocole dans un emplacement local approprié au projet ; le référencer depuis AGENTS.md ou le mécanisme d'instructions de dépôt du client, puis démarrer dans le bon checkout. Respecter règles du projet, approbations et permissions limitées. Ne jamais supposer que le fichier autorise de nouveaux accès, des identifiants, de la CI hébergée ou une release. Utiliser les commandes de test natives et vérifier le paquet/staging exact.

### Chat classique tour par tour

Joindre le protocole et coller le prompt de démarrage. Obtenir un état de fin de tour concis et une reprise copiable s'il reste du travail significatif. Ne pas attendre de notifications spontanées ou de travail autonome : un workflow d'arrière-plan compatible est nécessaire. Joindre à nouveau le contexte dans une nouvelle conversation si besoin.

## 2. Laisser l’assistant recommander un niveau

- **Lite :** script, petit outil ou prototype. Feuille de route courte, note d'acceptation et tests réels ciblés ; aucune suite BAT, spécification complète ni F9 imposés.
- **Standard :** application web, bibliothèque, API ou application de bureau. Docs principales, tests automatisés et vérifications paquet/staging.
- **Full :** jeu/produit commercial complet. Specs de jalons en dix champs, lanceur en un clic, contrôles F9, registre des assets commerciaux, tests natifs.

Discuter d'une montée en niveau seulement si le projet grandit. Aucun niveau n'autorise à négliger confidentialité, approbation, vérification ou sécurité.

## 3. Démarrer et maintenir à jour

La découverte et l'approbation de la feuille de route précèdent l'approbation séparée de la spécification (note d'acceptation en Lite), puis l'implémentation. Garder les livrables approuvés et preuves de test dans le dépôt. Si possible, utiliser un vrai bouton Continuer ; sinon copier le prochain prompt. Continuer ne vaut ni approbation ni preuve de réussite. Le protocole est une méthode, pas une permission ou garantie de disponibilité d'un outil/UI.

## 4. Dépannage

- Skill introuvable ? Vérifiez le chemin exact dans le tableau, gardez `SKILL.md` et `references/` ensemble, puis redémarrez ou actualisez la liste des skills si le client le permet.
- Pas de fonction Skills ? Utilisez la méthode du fichier Markdown unique. Aucun installateur ni service supplémentaire n’est nécessaire.
- Vous hésitez sur le niveau ? Décrivez le projet et laissez l’assistant recommander un niveau lors de la découverte ; aucun document propre à un niveau n’est à préparer.
- L’assistant saute une vérification ? Demandez-lui de récupérer le périmètre approuvé et de présenter des preuves issues de l’exécution réelle ou du build exact avant de continuer.

Pour la méthode généraliste originale, voir [l'ancienne version](../legacy/v1.0.0/README.md).
