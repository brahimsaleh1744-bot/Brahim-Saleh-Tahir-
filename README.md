<p align="center">
  <img src="assets/banner.svg" alt="FLOOD" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/GUI-Tkinter-ff6f00" alt="Tkinter">
  <img src="https://img.shields.io/badge/joueurs-2-43a047" alt="2 joueurs">
  <img src="https://img.shields.io/badge/Université%20de%20Bordeaux-MIASHS-1e88e5" alt="MIASHS Bordeaux">
</p>

<h3 align="center">Inonde le plateau de ta couleur avant ton adversaire 🌊</h3>

---

## 🎮 Le jeu

**Flood** est un jeu de stratégie à deux joueurs sur une grille de cases colorées.

- Le **joueur A** part du coin **en haut à gauche**, le **joueur B** du coin **en bas à droite**.
- À chaque tour, un joueur choisit une couleur : sa zone prend cette couleur et **absorbe toutes les cases voisines** de la même couleur.
- Le score augmente avec la taille de la zone conquise.
- Le premier qui contrôle **la moitié du plateau** gagne. Si les deux joueurs n'ont plus de coups, c'est le meilleur score qui l'emporte. 🏆

## ⌨️ Commandes

| Couleur | 🟥 | 🟩 | 🟦 | 🟨 | 🟪 | 🩵 | 🟧 | ⬜ |
|:--|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| **Joueur A** | `A` | `Z` | `E` | `R` | `Q` | `S` | `D` | `F` |
| **Joueur B** | `U` | `I` | `O` | `P` | `J` | `K` | `L` | `M` |

Les deux joueurs jouent sur le même clavier.

## ⚙️ Configuration

Avant chaque partie, une fenêtre permet de régler :

| Paramètre | Plage |
|:--|:-:|
| Noms des joueurs | libre |
| Nombre de lignes | 8 – 24 |
| Nombre de colonnes | 8 – 30 |
| Nombre de couleurs | 4 – 8 |

Le nombre de coups par joueur est calculé selon la taille du plateau et le nombre de couleurs.

## 🚀 Lancer le jeu

Il suffit de **Python 3** (Tkinter est inclus par défaut).

```bash
git clone https://github.com/brahimsaleh1744-bot/Brahim-Saleh-Tahir-.git
cd Brahim-Saleh-Tahir-
python flood.py
```

## 🧠 Comment ça marche

Le cœur du jeu est un algorithme de **remplissage par diffusion** (*flood fill*) récursif :

```python
def flood(row, col, old, new):
  if row < 0 or row >= len(win.grid) or col < 0 or col >= len(win.grid[0]):
    return 0                      # hors du plateau
  if win.grid[row][col]['bg'] != old:
    return 0                      # case d'une autre couleur
  win.grid[row][col]['bg'] = new  # on la recolore...
  return 1 + flood(row+1, col, old, new) + flood(row-1, col, old, new) \
           + flood(row, col-1, old, new) + flood(row, col+1, old, new)
```

Chaque case recolorée relance l'exploration vers ses 4 voisines. Le nombre total de cases touchées donne le score du coup.

## 📁 Structure

```
flood-game/
├── flood.py      # le jeu : configuration, plateau, clavier, flood fill, victoire
├── ezTK.py       # boîte à outils Tkinter fournie en cours (C. Schlick)
└── assets/
    └── banner.svg
```

## 👤 Auteur

**Brahim Saleh Tahir**, étudiant en L3 MIASHS à l'Université de Bordeaux.

Ce projet a été réalisé en L1 MIASHS (2024-2025), dans le cadre du cours d'informatique.

Projet réalisé à partir du squelette et de la bibliothèque `ezTK` de **Christophe Schlick**.
