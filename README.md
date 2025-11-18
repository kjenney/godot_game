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

**First, create the folders:**
- In FileSystem, right-click `res://` → **Create Folder** → name it `scenes`
- Right-click `res://scenes/` → **Create Folder** → name it `characters`

**Create the scene:**
- Click **Scene** (top-left) → **New Scene**
- Click **Other Node** and search for `CharacterBody2D` → **Create**
- Rename it to "Player" (in the Scene panel, right-click the node → Rename)
- Right-click Player → **Add Child Node** → search `AnimatedSprite2D` → **Create**
- Right-click Player → **Add Child Node** → search `CollisionShape2D` → **Create**
- Right-click Player → **Add Child Node** → search `Camera2D` → **Create**

**Configure AnimatedSprite2D:**
- Select the AnimatedSprite2D node
- In Inspector, find **Sprite Frames** → click **[empty]** → **New SpriteFrames**
- Click the SpriteFrames you just created to open the animation editor (bottom panel)
- You'll see "default" animation - this is fine for now (we'll add sprites later)

**Configure CollisionShape2D:**
- Select the CollisionShape2D node
- In Inspector, find **Shape** → click **[empty]** → **New CircleShape2D**
- Click the CircleShape2D, then set **Radius** to `16`

**Configure Camera2D:**
- Select the Camera2D node
- In Inspector, check the box **Enabled**

**Attach script and save:**
- Select the Player (root) node
- Click the script icon (scroll/page icon) or press Ctrl+A
- Click **Load** and select `res://scripts/player.gd`
- Save the scene: **Scene → Save Scene** → save as `res://scenes/characters/player.tscn`

### 7. Create Placeholder Sprites (Optional but Recommended)

Without sprites, your characters will be invisible. Let's create simple colored placeholders:

**Generate placeholder images:**
- In Godot, go to **File → Run Script** (top menu)
- Navigate to and select `res://scripts/create_placeholders.gd`
- Click **Run**
- Check the **Output** panel - you should see "Created: res://assets/sprites/..."
- Press **F5** in the FileSystem panel to refresh and see the new files

This creates three 32x32 colored squares:
- `warrior_placeholder.png` (blue)
- `rogue_placeholder.png` (green)
- `mage_placeholder.png` (purple)

**Create SpriteFrames for each character:**

For **Warrior**:
- In FileSystem, right-click `res://resources/characters/` → **New Resource...**
- Search for `SpriteFrames` → **Create**
- Save as `warrior_frames.tres`
- The SpriteFrames editor will open at the bottom
- You'll see "default" animation - click the "+" next to it to add a frame
- In the file browser, navigate to `res://assets/sprites/warrior_placeholder.png` and select it
- Click **Open** - the blue sprite will appear
- Close the SpriteFrames editor

Repeat for **Rogue** (save as `rogue_frames.tres`, use `rogue_placeholder.png`) and **Mage** (save as `mage_frames.tres`, use `mage_placeholder.png`).

**Assign SpriteFrames to Character Data:**
- In FileSystem, double-click `res://resources/characters/warrior_data.tres`
- In Inspector, find **Sprite Frames** → click **[empty]** dropdown
- Select **Load** → navigate to `res://resources/characters/warrior_frames.tres`
- Repeat for `rogue_data.tres` (assign `rogue_frames.tres`) and `mage_data.tres` (assign `mage_frames.tres`)
- Save all (Ctrl+S)

Now your characters will be visible as colored squares!

### 8. Create Character Selection (`character_selection.tscn`)

**First, create the folder:**
- In FileSystem, right-click `res://scenes/` → **Create Folder** → name it `ui`

**Create the scene:**
- Click **Scene** → **New Scene**
- Click **User Interface** (this creates a Control node)
- Rename the root node to "CharacterSelection"

**Add the container:**
- Right-click CharacterSelection → **Add Child Node** → search `VBoxContainer` → **Create**

**Add UI elements (all as children of VBoxContainer):**
- Right-click VBoxContainer → **Add Child Node** → search `Label` → **Create**
  - Rename this Label to "CharacterName"
- Right-click VBoxContainer → **Add Child Node** → `Label` → **Create**
  - Rename to "Description"
- Right-click VBoxContainer → **Add Child Node** → search `CenterContainer` → **Create**
  - Rename to "CharacterDisplay"
- Right-click **CharacterDisplay** → **Add Child Node** → search `TextureRect` → **Create**
  - Rename to "CharacterSprite"
- Right-click VBoxContainer → **Add Child Node** → `Label` → **Create**
  - Rename to "Stats"
- Right-click VBoxContainer → **Add Child Node** → search `HBoxContainer` → **Create**

**Add the button:**
- Right-click HBoxContainer → **Add Child Node** → search `Button` → **Create**
- Rename to "Select"
- Select the Select button
- In Inspector, find **Text** and type: `SELECT CHARACTER`

**Attach script and configure:**
- Select the CharacterSelection (root) node
- Click the script icon or press Ctrl+A → **Load** → select `res://scripts/character_selection.gd`
- With CharacterSelection still selected, look in the **Inspector panel** (right side)
- Scroll down in the Inspector until you see **Characters** (should be right below the Script path)
- Click on **Characters** → you'll see "Array[CharacterData] (size 0)"
- Change the array size from `0` to `3` (click the number or the arrows)
- Three elements will appear: [0], [1], [2]
- Click the dropdown next to each element and select:
  - Element 0: `res://resources/characters/warrior_data.tres`
  - Element 1: `res://resources/characters/rogue_data.tres`
  - Element 2: `res://resources/characters/mage_data.tres`
- Save the scene: **Scene → Save Scene** → save as `res://scenes/ui/character_selection.tscn`

### 9. Create Test Level (`test_level.tscn`)

**First, create the folder:**
- In FileSystem, right-click `res://scenes/` → **Create Folder** → name it `levels`

**Create the scene:**
- Click **Scene** → **New Scene**
- Click **Other Node** → search `Node2D` → **Create**
- Rename the root node to "GameWorld"

**Add background ColorRect:**
- Right-click GameWorld → **Add Child Node** → search `ColorRect` → **Create**
- Rename to "Background"
- Select the Background node
- Find **Color** and click it to choose a color (e.g., dark green/gray for grass/ground)
- In Inspector, find **Layout** section  → look for **Transform**  → look for **Size**
- Set **Size** to `X: 1000`, `Y: 1000`
- Set **Position** to `X: 0`, `Y: 0` if needed

**Add player spawn point:**
- Right-click GameWorld → **Add Child Node** → search `Marker2D` → **Create**
- Rename to **"PlayerSpawnPoint"**
- Select PlayerSpawnPoint, got to **Transfort** and set Position to `X: 500`, `Y: 500` (center of map)
- Note: The player will be spawned dynamically by the script, not placed manually

**Attach script and save:**
- Select the GameWorld (root) node
- Click the script icon or press Ctrl+A → **Load** → select `res://scripts/game_world.gd`
- In Inspector, you'll see **Player Scene** variable
- Click the dropdown → navigate to and select `res://scenes/characters/player.tscn`
- Save the scene: **Scene → Save Scene** → save as `res://scenes/levels/test_level.tscn`

### 10. Set Main Scene
- **Project → Project Settings → Application → Run**
- Main Scene: `character_selection.tscn`

### 11. Run the Game!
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
