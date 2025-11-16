# Quick Start - Test in 10 Minutes!

Want to see it working FAST? Follow this minimal setup with placeholder graphics.

## Ultra-Quick Setup (No Custom Sprites Needed)

### 1. Create Project Structure

Create these folders in your project:
- `res://scripts/`
- `res://scenes/`
- `res://characters/`

### 2. Add the Scripts

Copy these files to `res://scripts/`:
- `player.gd`
- `character_data.gd`
- `game_manager.gd`
- `game_world.gd`

### 3. Setup GameManager Autoload

1. **Project > Project Settings > Autoload**
2. Path: `res://scripts/game_manager.gd`
3. Name: `GameManager`
4. Click **Add**

### 4. Create Player Scene (5 minutes)

1. **Scene > New Scene**
2. Add **CharacterBody2D** (rename to "Player")
3. Add child: **AnimatedSprite2D**
4. Add child: **CollisionShape2D** → Set Shape to **CapsuleShape2D**

**AnimatedSprite2D setup:**
1. Select AnimatedSprite2D
2. Inspector > Sprite Frames > **New SpriteFrames**
3. Click on the new SpriteFrames to open bottom panel
4. You'll see "default" animation

**Use Godot Icon as placeholder:**
1. In bottom panel, click "Add frames from sprite sheet" (grid icon)
2. Navigate to `res://icon.svg`
3. Click **Add 1 Frame**
4. Do this for each animation OR just use "default" for now

**Add animations (optional but recommended):**
- Click "Add Animation" button
- Create: `idle_down`, `walk_down`, `walk_up`, `walk_left`, `walk_right`
- Add the Godot icon to each (we'll add directional animations later)
- Or just rename "default" to "idle" and use that for everything

**Attach Script:**
1. Select Player node
2. Click script icon or Ctrl+N
3. Choose `res://scripts/player.gd`
4. Click **Load**

**Save:** `res://scenes/player.tscn`

### 5. Create Character Data (2 minutes)

We'll skip the resource files for now and do it in code.

Create `res://scripts/default_characters.gd`:

```gdscript
extends Node

static func create_hero() -> CharacterData:
	var hero = CharacterData.new()
	hero.character_name = "Hero"
	hero.description = "Balanced fighter"
	hero.base_speed = 150.0
	hero.max_health = 6
	hero.attack_power = 1
	return hero

static func create_knight() -> CharacterData:
	var knight = CharacterData.new()
	knight.character_name = "Knight"
	knight.description = "Slow but strong"
	knight.base_speed = 120.0
	knight.max_health = 8
	knight.attack_power = 2
	return knight

static func create_rogue() -> CharacterData:
	var rogue = CharacterData.new()
	rogue.character_name = "Rogue"
	rogue.description = "Fast and nimble"
	rogue.base_speed = 200.0
	rogue.max_health = 4
	rogue.attack_power = 1
	rogue.has_dash = true
	return rogue
```

### 6. Create Simple Game World (2 minutes)

1. **Scene > New Scene**
2. Add **Node2D** (rename to "GameWorld")
3. Add child: **Marker2D** (rename to "PlayerSpawnPoint")
   - Set position to (500, 300) in Inspector
4. Add child: **Camera2D**
   - Check "Enabled" in Inspector
   - Attach `camera_follow.gd` script

**Add a simple floor:**
1. Add child to GameWorld: **ColorRect**
2. Set Size: (2000, 2000)
3. Set Position: (-1000, -1000)
4. Set Color: Dark green or brown (looks like grass/ground)

**Attach Script:**
1. Select GameWorld node
2. Attach `game_world.gd`
3. In Inspector, drag `res://scenes/player.tscn` to "Player Scene"

**Save:** `res://scenes/game_world.tscn`

### 7. Simple Test (Skip Character Selection)

Modify `game_world.gd` temporarily:

```gdscript
extends Node2D

@export var player_scene: PackedScene
@onready var spawn_point = $PlayerSpawnPoint

func _ready():
	# FOR TESTING: Create a default character
	var test_character = CharacterData.new()
	test_character.character_name = "Test Hero"
	test_character.base_speed = 150.0
	test_character.max_health = 6
	GameManager.set_character(test_character)
	
	spawn_player()

# ... rest of the script stays the same
```

### 8. Test It!

1. Go to **Project > Project Settings > Application > Run**
2. Set Main Scene to `res://scenes/game_world.tscn`
3. Press **F5**

You should see:
- A colored rectangle (the floor)
- The Godot icon (your placeholder character)
- Use **WASD** or **Arrow Keys** to move around!

**Troubleshooting:**
- If nothing appears: Check the camera is enabled
- If character doesn't move: Check Input Map (should have default ui_* actions)
- If camera doesn't follow: Make sure camera_follow.gd is attached

## What You Have Now

✅ A working character that moves in 8 directions
✅ Smooth camera following
✅ Character data system ready for expansion
✅ Framework for multiple characters

## Next Steps (In Order of Priority)

### Make it Look Better:
1. **Replace placeholder sprite** with actual character sprite
2. **Add directional animations** (walk_up, walk_down, walk_left, walk_right)
3. **Add idle animations** for each direction

### Add Gameplay:
1. **Add walls/obstacles:** Use TileMap or StaticBody2D nodes
2. **Add collectibles:** Hearts, coins, etc. (use Area2D)
3. **Add enemies:** Simple patrolling enemies

### Add Character Selection:
1. Once you have 2+ characters working, implement the selection screen
2. Use `character_selection.gd` script
3. Create the UI scene

### Add More Features:
1. **Combat system:** Sword attacks, damage
2. **Health system:** Display hearts, take damage
3. **Inventory:** Collect and use items
4. **Multiple rooms:** Load different scenes

## Quick Sprite Resources (Free)

If you need free sprites to test with:

1. **itch.io** - Search "top down character sprites"
2. **OpenGameArt.org** - Lots of free Zelda-style sprites
3. **Kenney.nl** - Free asset packs (Tiny Town is great for top-down)

Look for "16x16" or "32x32" sprite sheets with:
- 4 or 8 directional walk cycles
- Idle animations
- Attack animations (optional for now)

## Import Sprites

1. Drag sprite sheet into project
2. Click on it in FileSystem
3. In Import tab, set **Filter: Nearest** (for pixel art)
4. Click **Reimport**

This keeps pixels sharp!

## Ready to Improve?

Once you have the basic movement working, check out:
- `SETUP_GUIDE.md` - Full detailed setup with character selection
- `CHARACTER_EXAMPLES.md` - Ideas for different character types

Have fun building your Zelda-style game! 🎮⚔️
