# ⏲️ Horloge : alarme et minuteur en Python

Une petite application en ligne de commande qui propose une **alarme** et un **minuteur**, avec des sonneries.

## ✨ Fonctionnalités

- ⏰ **Alarme** : réglez une heure au format `HH:MM:SS` et suivez l'attente grâce à une barre de progression.
- ⏳ **Minuteur** : saisissez les heures, les minutes et les secondes, puis suivez le compte à rebours.
- 🔊 **Sons** : un son se déclenche à l'approche de la fin du minuteur, puis une sonnerie tourne en boucle jusqu'à ce que vous l'arrêtiez.
- ✅ **Contrôle des saisies** : les valeurs invalides sont refusées et redemandées.

## 📋 Prérequis

- Python **3.10** ou plus récent (le script utilise `match`)
- Les bibliothèques [rich](https://pypi.org/project/rich/) et [pygame](https://pypi.org/project/pygame/)
- Une sortie audio

## 🚀 Installation

1. Clonez ou téléchargez ce dépôt, puis ouvrez un terminal dans son dossier.
2. Installez les dépendances :

```bash
pip install -r requirements.txt
```

3. Vérifiez que les fichiers audio sont présents à côté du script :

```
.
├── horloge.py
├── alarm.mp3               # sonnerie de l'alarme
├── sonnerie_minuteur.mp3   # sonnerie de fin du minuteur
├── 10_secondes.wav         # son des dernières secondes
└── README.md
```

## ▶️ Utilisation

Lancez la commande depuis le dossier du projet, pour que les sons soient trouvés :

```bash
python horloge.py
```

Le menu s'affiche :

```
1. Alarm
2. Minuteur
3. Quitter
```

### Alarme

Choisissez `1`, puis entrez une heure, par exemple `18:30:00`.

### Minuteur

Choisissez `2`, puis répondez aux trois questions (heures, minutes, secondes).

### Arrêter la sonnerie

Tapez `q`, puis appuyez sur **Entrée**.

## ⚠️ Limites connues

- L'alarme ne peut être réglée que pour une heure à venir **le jour même**.
- Le terminal doit rester ouvert jusqu'à la sonnerie.
- L'alarme et le minuteur comptent les secondes avec `time.sleep` : un léger décalage peut apparaître sur les longues durées.
- Une seule alarme ou un seul minuteur à la fois.

## 🤝 Contribuer

Les suggestions et les améliorations sont les bienvenues : ouvrez une *issue* ou une *pull request*.