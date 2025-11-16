# 🎬 SCENE STRUCTURES REFERENCE

This document shows the exact node structure for each scene.
Copy these structures when creating your scenes in Godot.

## 📁 SCENE 1: Player (`player.tscn`)

```
CharacterBody2D [Name: "Player"]
│
├── 📜 Script: res://scripts/player.gd
│
├── 🎨 AnimatedSprite2D [Name: "AnimatedSprite2D"]
│   └── Properties:
│       └── (Will be set by character data at runtime)
│
├── 🔵 CollisionShape2D [Name: "CollisionShape2D"]
│   └── Shape: CircleShape2D
│       └── Radius: 16
│
└── 📷 Camera2D [Name: "Camera2D"]
    └── Properties:
        ├── Enabled: ✓ (checked)
        ├── Position Smoothing: Enabled (optional)
        └── Smoothing Speed: 5.0 (optional)
```

**Steps to Create:**
1. New Scene → Other Node → CharacterBody2D
2. Rename to "Player"
3. Attach `player.gd` script
4. Add AnimatedSprite2D child (keep default name)
5. Add CollisionShape2D child
   - Click "Shape" in Inspector
   - Choose "New CircleShape2D"
   - Set radius to 16
6. Add Camera2D child
   - Check "Enabled" in Inspector
7. Save as `res://scenes/characters/player.tscn`

---

## 📺 SCENE 2: Character Selection (`character_selection.tscn`)

```
Control [Name: "CharacterSelection"]
│
├── 📜 Script: res://scripts/character_selection.gd
│   └── Inspector Properties:
│       └── Characters (Array): 
│           ├── [0]: warrior_data.tres
│           ├── [1]: rogue_data.tres
│           └── [2]: mage_data.tres
│
└── 📦 VBoxContainer [Name: "VBoxContainer"]
    │
    ├── 🏷️ Label [Name: "CharacterName"]
    │   └── Properties:
    │       ├── Text: "Character Name"
    │       ├── Horizontal Alignment: Center
    │       └── Theme Overrides → Font Size: 48
    │
    ├── 🏷️ Label [Name: "Description"]
    │   └── Properties:
    │       ├── Text: "Character description"
    │       ├── Horizontal Alignment: Center
    │       ├── Autowrap Mode: Word
    │       └── Theme Overrides → Font Size: 24
    │
    ├── 📦 CenterContainer [Name: "CharacterDisplay"]
    │   └── Properties:
    │       └── Custom Minimum Size: (256, 256)
    │   │
    │   └── 🖼️ TextureRect [Name: "CharacterSprite"]
    │       └── Properties:
    │           ├── Expand Mode: Keep Size Centered
    │           └── Stretch Mode: Keep Aspect Centered
    │
    ├── 🏷️ Label [Name: "Stats"]
    │   └── Properties:
    │       ├── Text: "Stats will appear here"
    │       ├── Horizontal Alignment: Center
    │       └── Theme Overrides → Font Size: 20
    │
    └── 📦 HBoxContainer [Name: "ButtonContainer"]
        │
        ├── 🔘 Button [Name: "PreviousButton"]
        │   └── Properties:
        │       └── Text: "< PREVIOUS"
        │
        ├── 🔘 Button [Name: "SelectButton"]
        │   └── Properties:
        │       └── Text: "SELECT CHARACTER"
        │
        └── 🔘 Button [Name: "NextButton"]
            └── Properties:
                └── Text: "NEXT >"
```

**Steps to Create:**
1. New Scene → User Interface → Control
2. Rename to "CharacterSelection"
3. Attach `character_selection.gd` script
4. Set Anchors Preset: Full Rect (use icon at top)
5. Add VBoxContainer child
   - Set Anchors: Center
   - Set Position to center of screen
6. Add all children as shown above
7. In Inspector for CharacterSelection:
   - Expand "Characters" property
   - Set Size to 3
   - Drag your character .tres files into the array
8. Save as `res://scenes/ui/character_selection.tscn`

**Optional Styling:**
- Add ColorRect as background (behind VBoxContainer)
- Add margins between elements using MarginContainer
- Use custom themes for buttons

---

## 🗺️ SCENE 3: Test Level (`test_level.tscn`)

```
Node2D [Name: "GameWorld"]
│
├── 📜 Script: res://scripts/game_world.gd
│
├── 🎨 ColorRect [Name: "Background"]
│   └── Properties:
│       ├── Color: Choose a ground color (e.g., green)
│       ├── Size: (2000, 2000)
│       └── Position: (-1000, -1000) [to center it]
│
└── 🎮 Player [Instance: "res://scenes/characters/player.tscn"]
    └── Position: (0, 0)
```

**Steps to Create:**
1. New Scene → Other Node → Node2D
2. Rename to "GameWorld"
3. Attach `game_world.gd` script
4. Add ColorRect child:
   - Name: "Background"
   - Size: 2000 x 2000
   - Position: -1000, -1000
   - Color: Pick something nice!
5. Instance Player scene:
   - Right-click GameWorld
   - "Instance Child Scene"
   - Select `player.tscn`
   - Position at (0, 0)
6. Save as `res://scenes/levels/test_level.tscn`

**Future Additions:**
```
GameWorld
├── Background
├── TileMap [for walls and obstacles]
├── EnemySpawner
├── Items (container)
│   ├── Coin1
│   ├── Coin2
│   └── HealthPotion
└── Player
```

---

## 📝 GAME_WORLD.GD SCRIPT

Make sure `game_world.gd` has this code to load the selected character:

```gdscript
extends Node2D

@onready var player = $Player

func _ready():
    # Load selected character from GameManager
    if GameManager.selected_character:
        player.load_character(GameManager.selected_character)
    else:
        print("Warning: No character selected!")
```

---

## 🎯 SCENE HIERARCHY SUMMARY

```
Project Root
│
├── scenes/
│   ├── characters/
│   │   └── player.tscn ...................... [CharacterBody2D]
│   │
│   ├── ui/
│   │   └── character_selection.tscn ......... [Control]
│   │
│   └── levels/
│       └── test_level.tscn .................. [Node2D]
│
├── scripts/
│   ├── player.gd
│   ├── character_selection.gd
│   ├── game_world.gd
│   └── ... (other scripts)
│
└── resources/
    └── characters/
        ├── warrior_data.tres
        ├── rogue_data.tres
        └── mage_data.tres
```

---

## ⚙️ INSPECTOR SETTINGS CHECKLIST

### Player Scene:
- [ ] player.gd attached to root CharacterBody2D
- [ ] AnimatedSprite2D node exists (exact name)
- [ ] CollisionShape2D has a shape assigned
- [ ] Camera2D is enabled

### Character Selection Scene:
- [ ] character_selection.gd attached to root Control
- [ ] Characters array has 3 elements (warrior, rogue, mage .tres)
- [ ] All labels have node names matching the script
- [ ] VBoxContainer is centered on screen

### Test Level Scene:
- [ ] game_world.gd attached to root Node2D
- [ ] Player scene is instanced (not just node)
- [ ] Background is large enough to see

---

## 🎨 VISUAL LAYOUT TIPS

### For Character Selection:
```
┌──────────────────────────────────────┐
│                                      │
│         CHARACTER NAME               │
│                                      │
│       Character description          │
│         goes here                    │
│                                      │
│     ┌──────────────────┐             │
│     │                  │             │
│     │  Character Icon  │             │
│     │                  │             │
│     └──────────────────┘             │
│                                      │
│    Speed: 180  Health: 8            │
│        Attack: 2                     │
│                                      │
│  [< PREVIOUS] [SELECT] [NEXT >]     │
│                                      │
└──────────────────────────────────────┘
```

### For Test Level:
```
┌────────────────────────────────────┐
│  ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓  │ ← Walls
│  ▓                            ▓  │
│  ▓     🎮 ← Player            ▓  │
│  ▓                            ▓  │
│  ▓                            ▓  │
│  ▓         Open area          ▓  │
│  ▓                            ▓  │
│  ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓  │
└────────────────────────────────────┘
```

---

## 🔗 NODE PATH REFERENCE

When writing scripts, these are the node paths you'll use:

```gdscript
# In player.gd:
@onready var animated_sprite = $AnimatedSprite2D
@onready var collision = $CollisionShape2D
@onready var camera = $Camera2D

# In character_selection.gd:
@onready var character_name_label = $VBoxContainer/CharacterName
@onready var character_description = $VBoxContainer/Description
@onready var character_sprite = $VBoxContainer/CharacterDisplay/CharacterSprite
@onready var stats_label = $VBoxContainer/Stats

# In game_world.gd:
@onready var player = $Player
@onready var background = $Background
```

---

## 💾 SAVING CHECKLIST

After creating each scene, verify:
- [ ] Scene saved in correct folder
- [ ] Script attached to root node
- [ ] All @onready variables match node names exactly
- [ ] No typos in node names
- [ ] Scene can be instantiated without errors

---

## 🆘 Common Mistakes

❌ **Wrong Node Names**
- Script expects "AnimatedSprite2D" but you named it "AnimSprite"

❌ **Missing Nodes**  
- Forgot to add Camera2D to player

❌ **Wrong Node Type**
- Used Sprite2D instead of AnimatedSprite2D

❌ **Script Not Attached**
- Created nodes but forgot to attach script

✅ **Solution**: Double-check node names and types match exactly!

---

Ready to build! Follow this guide exactly and you'll have a working game! 🎮
