# 🌱 GAME DESIGN DOCUMENT
## Roots of Resistance

---

## 📋 Informations du projet

- **Titre** : Roots of Resistance
- **Genre** : Tower Defense
- **Plateforme** : Mobile (iOS / Android)
- **Public cible** : 8-12 ans, joueurs casual
- **Durée de jeu** : 30 niveaux (environ 10-15 heures)
- **Thème** : Nature vs Machines, écologie, défense

---

## 🎯 Pitch du jeu (en 5 lignes)

**"Roots of Resistance"** est un tower defense coloré où tu protèges un arbre sacré contre des robots pollueurs. Plante des fleurs défensives, des champignons ralentisseurs et des lianes soigneuses le long du chemin que suivent les ennemis. Chaque plante grandit avec le temps et devient plus puissante. Gagne des gouttes de rosée (la monnaie du jeu) pour placer plus de défenses. Sauve la forêt niveau après niveau en repoussant les vagues de machines !

---

## 🌍 Univers

### Histoire courte

Il y a longtemps, la forêt vivait en paix grâce à l'**Arbre-Cœur**, un arbre magique qui donne vie à toute la nature. Mais un jour, des **Robots Gris** venus d'une usine lointaine ont décidé de couper l'arbre pour construire une ville de métal. Les plantes et fleurs de la forêt se réveillent pour défendre leur maison. **Tu es le Gardien de la Forêt**, capable de faire pousser des plantes défensives pour protéger l'Arbre-Cœur !

### Ton et ambiance

- **Mignon et coloré** : style cartoon, couleurs vives (vert, bleu, jaune, violet).
- **Apaisant mais rythmé** : musique douce avec des sons de nature, mais le gameplay est dynamique.
- **Pas violent** : les robots "tombent en panne" avec des étincelles, pas de sang ni destruction réaliste.
- **Message positif** : la nature est forte quand on travaille ensemble !

### Style graphique

- **2D vue de dessus** (comme une carte au trésor).
- **Dessin simple** : style "flat design" ou aquarelle numérique.
- **Animations fluides** : les plantes bougent doucement, les robots avancent mécaniquement.

---

## 🌸 Types d'unités côté NATURE (tes défenses)

### 1. Solara (Tournesol Solaire)

- **Rôle** : DPS (dégâts)
- **Attaque** : Lance des graines de lumière sur un ennemi à moyenne portée.
- **Coût** : 50 gouttes de rosée
- **Dégâts** : 10 par tir
- **Cadence** : 1 tir/seconde
- **Portée** : 3 cases
- **Spécial** : Tire plus vite quand il y a du soleil (certains niveaux ont météo).

### 2. Gloomshroom (Champignon des Ombres)

- **Rôle** : Zone de dégâts (AOE)
- **Attaque** : Émet un nuage de spores toxiques qui touche TOUS les ennemis autour de lui.
- **Coût** : 75 gouttes de rosée
- **Dégâts** : 5 par seconde à tous les ennemis dans la zone
- **Cadence** : Permanent (dégâts continus)
- **Portée** : 1.5 cases (cercle)
- **Spécial** : Courte portée mais très efficace contre les groupes.

### 3. Frostpetal (Pétale Givré)

- **Rôle** : Ralentissement (slow)
- **Attaque** : Souffle un vent glacé qui ralentit les ennemis de 50%.
- **Coût** : 60 gouttes de rosée
- **Dégâts** : 2 par tir
- **Cadence** : 1 tir/seconde
- **Portée** : 2.5 cases
- **Spécial** : Ne fait presque pas de dégâts, mais super utile pour gagner du temps.

### 4. Vinetangle (Liane Entrelacée)

- **Rôle** : Contrôle / Immobilisation
- **Attaque** : Immobilise UN ennemi pendant 3 secondes (puis recharge).
- **Coût** : 100 gouttes de rosée
- **Dégâts** : 0
- **Cadence** : 1 immobilisation toutes les 8 secondes
- **Portée** : 2 cases
- **Spécial** : Idéal contre les ennemis rapides ou les boss.

### 5. Healbloom (Fleur Soigneuse)

- **Rôle** : Support / Soin
- **Attaque** : Pas d'attaque, mais répare l'Arbre-Cœur (+10 PV toutes les 5 secondes).
- **Coût** : 80 gouttes de rosée
- **Soins** : +10 PV / 5 secondes
- **Cadence** : Permanent
- **Portée** : N/A (soigne toujours l'arbre)
- **Spécial** : Peut sauver une partie presque perdue !

---

## 🤖 Types d'ENNEMIS (les machines)

### 1. ScrapBot (Robot Ferraille)

- **Rôle** : Ennemi basique
- **PV** : 50
- **Vitesse** : 1.0 (normale)
- **Dégâts à l'arbre** : 10
- **Récompense** : 25 gouttes de rosée
- **Spécial** : Rien, juste avance et attaque l'arbre.

### 2. RushDrone (Drone Rapide)

- **Rôle** : Ennemi rapide
- **PV** : 30
- **Vitesse** : 2.0 (très rapide)
- **Dégâts à l'arbre** : 5
- **Récompense** : 30 gouttes de rosée
- **Spécial** : Difficile à toucher, il faut bien placer ses plantes.

### 3. TankTread (Chenille Blindée)

- **Rôle** : Tank
- **PV** : 150
- **Vitesse** : 0.5 (très lent)
- **Dégâts à l'arbre** : 25
- **Récompense** : 50 gouttes de rosée
- **Spécial** : Résiste longtemps, bloque les autres ennemis derrière lui.

### 4. FlyerBot (Robot Volant)

- **Rôle** : Ennemi aérien
- **PV** : 40
- **Vitesse** : 1.2 (normale+)
- **Dégâts à l'arbre** : 8
- **Récompense** : 35 gouttes de rosée
- **Spécial** : Vole au-dessus du chemin, ignore certains obstacles. (Débloqué niveau 6+)

### 5. MegaCrusher (Broyeur Géant) — BOSS

- **Rôle** : Boss de fin de monde
- **PV** : 500
- **Vitesse** : 0.3 (très lent)
- **Dégâts à l'arbre** : 50
- **Récompense** : 200 gouttes de rosée
- **Spécial** : Tous les 10 secondes, il émet une onde de choc qui désactive les plantes proches pendant 2 secondes.

---

## 🎮 Boucle de gameplay principale

Voici ce que tu fais **dans chaque niveau** :

1. **Tu observes le chemin** : tu vois par où les robots vont arriver.
2. **Tu reçois des gouttes de rosée de départ** (ex : 200 gouttes).
3. **Tu places des plantes** en tapant sur le terrain (elles coûtent des gouttes).
4. **Les vagues d'ennemis arrivent** (ex : 5 vagues de 10 robots).
5. **Tes plantes attaquent automatiquement** les robots qui passent.
6. **Les robots détruits donnent des gouttes** (pour placer plus de plantes).
7. **Tu améliores ou ajoutes des plantes** entre les vagues.
8. **Si tous les robots sont détruits** : tu gagnes ! ✅
9. **Si l'Arbre-Cœur tombe à 0 PV** : tu perds. ❌

**Entre les niveaux**, tu peux :
- Débloquer de nouvelles plantes.
- Améliorer tes plantes (plus de dégâts, portée, etc.).
- Choisir le prochain niveau.

---

## 🗺️ Système de niveaux

### Structure globale

- **3 Mondes** de 10 niveaux chacun (30 niveaux au total).
  - **Monde 1 : Forêt Verte** (facile, tutoriel)
  - **Monde 2 : Marais Brumeux** (moyen, ennemis volants)
  - **Monde 3 : Montagne Rocheuse** (difficile, boss final)

### Système d'étoiles

Chaque niveau peut donner **0 à 3 étoiles** :
- ⭐ **1 étoile** : Niveau terminé.
- ⭐⭐ **2 étoiles** : Terminé avec l'Arbre-Cœur à plus de 50% PV.
- ⭐⭐⭐ **3 étoiles** : Terminé sans perdre un seul PV (perfect).

### Progression linéaire

- Les niveaux se débloquent un par un.
- Pour débloquer le Monde 2, il faut finir le niveau 10 du Monde 1.
- Pour débloquer le Monde 3, il faut finir le niveau 10 du Monde 2.

### Difficulté croissante

Au fil des niveaux :
- **Plus d'ennemis par vague** (vague 1 : 5 ennemis → niveau 10 : 15 ennemis).
- **Nouveaux types d'ennemis** (RushDrone à partir du niveau 3, TankTread niveau 5, etc.).
- **Chemins plus longs et complexes** (virages, plusieurs chemins en même temps).
- **Moins de gouttes de rosée au départ** (niveau 1 : 300 gouttes → niveau 30 : 150 gouttes).
- **PV de l'Arbre-Cœur variables** (niveau 1 : 100 PV → niveau 30 : 50 PV).

---

## 📈 Progression du joueur

### Monnaie et ressources

#### Pendant le niveau :
- **Gouttes de Rosée** : monnaie pour placer des plantes.
  - Gagné en détruisant des ennemis.
  - Montant de départ variable selon le niveau.

#### Entre les niveaux :
- **Graines Magiques** : monnaie pour débloquer et améliorer les plantes.
  - On gagne 1 graine par étoile obtenue (max 3 par niveau).
  - Total possible : 90 graines (30 niveaux × 3 étoiles).

### Déblocage des plantes

| Niveau | Plante débloquée | Coût en Graines |
|--------|------------------|-----------------|
| 1 | **Solara** (tournesol) | Gratuit |
| 3 | **Gloomshroom** (champignon) | 5 graines |
| 5 | **Frostpetal** (ralentissement) | 8 graines |
| 8 | **Vinetangle** (immobilisation) | 12 graines |
| 12 | **Healbloom** (soin) | 15 graines |

### Amélioration des plantes

Dans le menu "Jardin" entre les niveaux, tu peux améliorer chaque plante :

| Amélioration | Effet | Coût en Graines |
|--------------|-------|-----------------|
| **Niveau 2** | +20% dégâts ou effet | 3 graines |
| **Niveau 3** | +20% portée | 3 graines |
| **Niveau 4** | -10% coût en gouttes | 2 graines |

> Chaque plante peut être améliorée jusqu'au **niveau 4 maximum**.

### Pouvoirs spéciaux de l'Arbre-Cœur

Au fil du jeu, l'Arbre-Cœur débloque des **pouvoirs d'urgence** (utilisables 1 fois par niveau) :

| Niveau | Pouvoir | Effet |
|--------|---------|-------|
| 5 | **Racines Géantes** | Immobilise tous les ennemis pendant 5 secondes |
| 10 | **Pluie Curative** | Rend 50 PV à l'Arbre-Cœur |
| 15 | **Tornade de Feuilles** | Inflige 50 dégâts à tous les ennemis sur le terrain |

---

## 🎨 Direction artistique

### Palette de couleurs

- **Vert forêt** : #2D5016 (foncé)
- **Vert clair** : #7CBB00 (herbe)
- **Bleu ciel** : #5DADE2 (fond)
- **Jaune soleil** : #F1C40F (Solara)
- **Violet mystique** : #9B59B6 (Gloomshroom)
- **Gris métal** : #7F8C8D (robots)

### Références visuelles (style)

- **Monument Valley** : couleurs douces, formes géométriques simples.
- **Plants vs Zombies** : clarté visuelle, plantes reconnaissables.
- **Alto's Adventure** : ambiance apaisante, animations fluides.

---

## 🎵 Direction sonore

### Musique

- **Menu principal** : mélodie douce au piano avec sons de nature (oiseaux, ruisseau).
- **Pendant le niveau** : musique rythmée mais pas stressante (marimba, guitare acoustique).
- **Victoire** : jingle joyeux (harpe, flûte).
- **Défaite** : son triste mais pas dramatique (piano lent).

### Effets sonores

- **Planter une plante** : "pop" doux + son de terre.
- **Tir de Solara** : "pew" lumineux.
- **Spores de Gloomshroom** : "pschhhh" aérien.
- **Robot détruit** : petite explosion métallique + étincelles.
- **Arbre-Cœur touché** : son de bois qui craque (pas violent).

---

## 🎯 Objectifs de design

### Piliers du jeu (ce qui est le plus important)

1. **Accessible** : un enfant de 8 ans doit comprendre sans lire de manuel.
2. **Stratégique** : il faut réfléchir où placer ses plantes, pas juste "spammer".
3. **Relaxant** : ambiance douce, pas de pression de temps (sauf les ennemis rapides).
4. **Gratifiant** : chaque victoire donne des étoiles et graines pour progresser.

### Ce qu'on veut éviter

- ❌ **Pay-to-win** : pas d'achats nécessaires pour gagner.
- ❌ **Trop de texte** : les tutoriels doivent être visuels.
- ❌ **Difficulté frustrante** : si un niveau est trop dur, on peut baisser la difficulté.
- ❌ **UI surchargée** : interface simple, gros boutons pour mobile.

---

## 📱 Spécificités mobile

### Contrôles

- **Tap** : Sélectionner une plante dans le menu.
- **Tap sur le terrain** : Placer la plante sélectionnée.
- **Tap sur une plante** : Voir ses stats ou la vendre (récupère 50% du coût).
- **Pinch zoom** : Pas nécessaire (la carte tient sur l'écran).
- **Swipe** : Non utilisé.

### Interface

- **HUD en haut** :
  - PV de l'Arbre-Cœur (barre verte).
  - Gouttes de Rosée actuelles (icône + nombre).
  - Vague actuelle (ex : "Vague 3/5").
  - Bouton pause (⏸️).

- **Menu des plantes en bas** :
  - Icônes des plantes disponibles (grandes, colorées).
  - Prix en gouttes affiché sur chaque icône.
  - Icône grisée si pas assez de gouttes.

### Performance

- **Cible** : 60 FPS sur iPhone 8 / Android équivalent.
- **Taille de l'app** : < 200 MB.
- **Batterie** : optimisé pour ne pas chauffer le téléphone.

---

## 🚀 Prochaines étapes

Ce GDD est un document vivant qui évoluera avec le projet. Les prochaines étapes sont :

1. ✅ **Valider le concept** (c'est fait !)
2. 🔄 **Choisir le moteur** (Unity ou Godot) → voir Partie 3
3. 🔄 **Créer un prototype jouable** → voir Partie 4
4. 🔄 **Tester et itérer** sur le gameplay
5. 🔄 **Ajouter l'art et le son**
6. 🔄 **Publier sur les stores**

---

**Document créé le** : 2025-11-14
**Version** : 1.0
**Auteur** : Gardien de la Forêt 🌱
