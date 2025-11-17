# 🎮 Godot 4 Zelda-Style Multi-Character Game

A top-down action-adventure game with multiple playable characters, built in Godot 4.

## 🌟 Features

- **3 Unique Characters**: Warrior, Rogue, and Mage
- **Character Selection Screen**: Browse and select your hero
- **Smooth 8-Direction Movement**: Classic Zelda-style controls
- **Resource-Based Character System**: Easy to add new characters
- **Extensible Architecture**: Ready for combat, abilities, and more

## 📦 What's Included

### Scripts (in `/scripts/` folder):
- `player.gd` - Main player controller with movement and animations
- `player_base.gd` - Alternative base class approach
- `character_data.gd` - Resource definition for character stats
- `character_selection.gd` - Character selection menu
- `game_manager.gd` - Global game state manager (autoload)
- `warrior.gd`, `rogue.gd`, `mage.gd` - Character-specific scripts
- `game_world.gd` - Level/world script
- `create_placeholders.gd` - Tool to generate test sprites

### Documentation:
- `docs/SETUP_GUIDE.md` - Complete step-by-step setup instructions
- `docs/ARCHITECTURE.md` - Visual diagrams of how systems connect
- `docs/QUICK_START.md` - Fast track to get running

## 🚀 Quick Start (5 Minutes)

### 1. Create New Godot 4 Project
- Open Godot 4
- Create new project
- Choose a location and name

### 2. Import Scripts
- Create a scripts directory in the new project in Godot
- Copy all files from `/scripts/` to your project's `res://scripts/` folder
- Godot will automatically detect and compile them

### 3. Setup GameManager Autoload
- Go to **Project → Project Settings → Globals → Autoload**
- Click the folder icon and select `res://scripts/game_manager.gd`
- Set Node Name to "GameManager"
- Click "Add"

### 4. Configure Input Map
- Go to **Project → Project Settings → Globals → Input Map**
- Verify these actions exist (they should be there by default):
  - `ui_left`, `ui_right`, `ui_up`, `ui_down`
  - `ui_accept` (Enter/Space)
- If any are missing, add them and map to Arrow Keys/WASD/Enter

### 5. Create Character Resources

**First, create the folders:**
- In FileSystem panel, right-click `res://` → **Create Folder** → name it `resources`
- Right-click `res://resources/` → **Create Folder** → name it `characters`

**Then create each character resource:**
- Right-click `res://resources/characters/` → **New Resource...**
- Type `CharacterData` in the search box and select it → **Create**
- Save as the filename below
- Fill in the Inspector panel on the right with these values:

**warrior_data.tres**:
```
Character Name: Warrior
Description: Strong and durable
Base Speed: 180
Max Health: 8
Attack Power: 2
Has Shield: ✓
```

**rogue_data.tres**:
```
Character Name: Rogue  
Description: Fast and agile
Base Speed: 220
Max Health: 5
Attack Power: 1
Has Dash: ✓
```

**mage_data.tres**:
```
Character Name: Mage
Description: Magical ranged attacks
Base Speed: 160
Max Health: 6
Attack Power: 1
Has Bow: ✓
```

### 6. Create Player Scene (`player.tscn`)
```
CharacterBody2D (Player)
├── AnimatedSprite2D
├── CollisionShape2D (CircleShape2D, radius 16)
└── Camera2D (enabled)
```
- Attach `player.gd` script to root
- Save as `res://scenes/characters/player.tscn`

### 7. Create Character Selection (`character_selection.tscn`)
```
Control (CharacterSelection)
└── VBoxContainer
    ├── Label (CharacterName)
    ├── Label (Description)  
    ├── TextureRect (CharacterSprite)
    ├── Label (Stats)
    └── HBoxContainer
        └── Button (Select) "SELECT CHARACTER"
```
- Attach `character_selection.gd` to root
- In Inspector, add all 3 character data to "Characters" array
- Save as `res://scenes/ui/character_selection.tscn`

### 8. Create Test Level (`test_level.tscn`)
```
Node2D (GameWorld)
├── ColorRect (background, size 1000x1000)
└── Player (instance of player.tscn)
```
- Attach `game_world.gd` to root
- Save as `res://scenes/levels/test_level.tscn`

### 9. Set Main Scene
- **Project → Project Settings → Application → Run**
- Main Scene: `character_selection.tscn`

### 10. Run the Game!
- Press **F5**
- Select a character
- Use **WASD** or **Arrow Keys** to move

## 🎮 Controls

### Character Selection:
- **← →** : Browse characters
- **Enter/Space** : Select character

### In Game:
- **WASD** or **Arrow Keys** : Move in 8 directions
- **(Future) Z** : Attack
- **(Future) X** : Special ability

## 📊 Character Stats Comparison

| Character | Speed | Health | Attack | Special Ability |
|-----------|-------|--------|--------|----------------|
| Warrior   | 180   | 8 ❤️   | 2 ⚔️   | Shield Block   |
| Rogue     | 220   | 5 ❤️   | 1 ⚔️   | Dash           |
| Mage      | 160   | 6 ❤️   | 1 ⚔️   | Magic Projectile |

## 🔧 How It Works

### Architecture Overview:
1. **Character Selection** → Player chooses character
2. **GameManager** → Stores selected character data
3. **Game World** → Loads player with selected character
4. **Player Script** → Applies character stats and handles movement

### Key Design Patterns:
- **Resource-Based Characters**: Easy to create new characters
- **Singleton GameManager**: Persistent data across scenes
- **Component-Based Player**: Sprite, collision, camera as children
- **Animation State Machine**: 8 directional animations

## 🎨 Adding Custom Sprites

Replace placeholder sprites with your own:

1. Create 32x32 pixel sprites for each character
2. Create 8 animations per character:
   - `idle_up`, `idle_down`, `idle_left`, `idle_right`
   - `walk_up`, `walk_down`, `walk_left`, `walk_right`
3. Create `SpriteFrames` resource
4. Assign to `CharacterData.sprite_frames`

**Tip**: Use Aseprite, Piskel, or Krita for pixel art!

## 🚀 Next Steps (Phase 2)

### Combat System:
- [ ] Add sword swing animation
- [ ] Create attack hitbox
- [ ] Implement damage system
- [ ] Add knockback effect

### Enemies:
- [ ] Create basic enemy AI
- [ ] Add patrol behavior  
- [ ] Implement chase logic
- [ ] Enemy health system

### UI:
- [ ] Health hearts display
- [ ] Stamina bar
- [ ] Item inventory
- [ ] Ability cooldown indicator

### Abilities:
- [ ] Warrior: Shield block reduces damage
- [ ] Rogue: Dash with invincibility frames
- [ ] Mage: Fire projectile spell

### Level Design:
- [ ] Multiple rooms
- [ ] Doors and keys
- [ ] Treasure chests
- [ ] Puzzles

## 📚 Resources

- **Godot Documentation**: https://docs.godotengine.org/en/stable/
- **GDScript Reference**: https://docs.godotengine.org/en/stable/tutorials/scripting/gdscript/
- **Godot 4 for Beginners**: Your project knowledge has full chapters!

## 🐛 Troubleshooting

**Character won't move:**
- Check Input Map in Project Settings
- Verify `player.gd` is attached
- Check console for errors (Ctrl+F11)

**Selection screen crashes or "GameManager not declared" errors:**
- Ensure GameManager is in Autoload (Project → Project Settings → Globals → Autoload)
- Verify character resources are assigned
- Check node names match script expectations

**Animations not working:**
- Create all 8 required animations
- Verify SpriteFrames assigned to character
- Check animation names match script exactly

## 💡 Tips for Beginners

1. **Test Often**: Run the game after each change
2. **Use Print Statements**: `print("Debug: ", variable)` is your friend
3. **Check the Console**: Output tab shows errors and prints
4. **Save Frequently**: Ctrl+S is your friend
5. **Start Simple**: Get basics working before adding features
6. **Read Project Knowledge**: The Godot Beginnings PDFs have great examples

## 🤝 Need Help?

Check the included documentation:
- `docs/SETUP_GUIDE.md` - Detailed setup instructions
- `docs/ARCHITECTURE.md` - Visual system diagrams
- `docs/QUICK_START.md` - Fastest path to running game

## 📝 License

Feel free to use this code for learning and your own projects!

---

**Built with ❤️ using Godot 4**

Happy game dev! 🎮✨
