# Setup Script Usage Guide

This document explains how to use the `setup_project.py` automation script.

## What Does It Do?

The `setup_project.py` script automates all the manual setup steps from `QUICK_START.md`:

1. ✅ Creates project folder structure (`scenes/`, `characters/`)
2. ✅ Generates `project.godot` configuration file
3. ✅ Sets up GameManager as an autoload
4. ✅ Creates `player.tscn` scene with CharacterBody2D, AnimatedSprite2D, and CollisionShape2D
5. ✅ Creates `game_world.tscn` scene with ColorRect floor, spawn point, and camera
6. ✅ Creates `default_characters.gd` helper script for test characters
7. ✅ Creates placeholder `icon.svg`
8. ✅ Modifies `game_world.gd` to auto-create a test character
9. ✅ Configures WASD + Arrow key controls

## Usage

### Basic Usage

Simply run the script from the project directory:

```bash
python3 setup_project.py
```

Or make it executable and run directly:

```bash
chmod +x setup_project.py
./setup_project.py
```

### Advanced Usage

You can specify a different project directory:

```bash
python3 setup_project.py /path/to/your/godot/project
```

## What Gets Created

After running the script, your project will have:

```
godot_game/
├── project.godot              # Main project configuration
├── icon.svg                   # Placeholder project icon
├── scenes/
│   ├── player.tscn           # Player scene (ready to add animations)
│   └── game_world.tscn       # Game world with spawn point and camera
├── scripts/
│   ├── default_characters.gd # Helper functions for test characters
│   ├── game_world.gd         # Modified with auto-test character
│   └── game_world.gd.backup  # Original backup
└── characters/               # Empty folder for character resources
```

## Next Steps

### 1. Open in Godot 4

1. Launch Godot 4
2. Click **Import**
3. Navigate to the project directory
4. Select `project.godot`
5. Click **Open**

### 2. Setup Sprite Animations

The player scene needs sprite animations configured:

1. Open `scenes/player.tscn`
2. Select the `AnimatedSprite2D` node
3. In Inspector: **SpriteFrames** > **New SpriteFrames**
4. Click the SpriteFrames resource to open the editor
5. Add frames from `icon.svg` (or your own sprites)

#### Quick Test Setup:
- Use the "default" animation with `icon.svg`
- This lets you test movement immediately

#### Full Setup:
Create these animations and add sprite frames:
- `idle_down`, `idle_up`, `idle_left`, `idle_right`
- `walk_down`, `walk_up`, `walk_left`, `walk_right`

### 3. Test the Game

Press **F5** in Godot to run the game!

You should see:
- ✓ A green ColorRect background (the floor)
- ✓ A player sprite (Godot icon or your sprite)
- ✓ Movement with WASD or Arrow keys
- ✓ Camera following the player smoothly

## Using Default Characters

The `default_characters.gd` script provides helper functions:

```gdscript
# In any script or scene:
var hero = DefaultCharacters.create_hero()
var knight = DefaultCharacters.create_knight()
var rogue = DefaultCharacters.create_rogue()
var mage = DefaultCharacters.create_mage()
var warrior = DefaultCharacters.create_warrior()

# Set as the active character:
GameManager.set_character(hero)
```

Each character has different stats:
- **Hero**: Balanced (150 speed, 6 health)
- **Knight**: Slow but tanky (120 speed, 8 health)
- **Rogue**: Fast and nimble (200 speed, 4 health, has dash)
- **Mage**: Ranged attacker (130 speed, 4 health, ranged)
- **Warrior**: Balanced fighter (140 speed, 7 health, has shield)

## Restoring Original Files

If you want to restore the original `game_world.gd`:

```bash
cp scripts/game_world.gd.backup scripts/game_world.gd
```

## Troubleshooting

### Script Fails to Run

**Issue**: Permission denied or import errors

**Solution**:
```bash
# Make sure you have Python 3
python3 --version

# Ensure script is executable
chmod +x setup_project.py
```

### Nothing Appears When Running Game

**Issue**: Black screen or no visuals

**Solutions**:
1. Make sure Camera2D has "Enabled" checked
2. Verify AnimatedSprite2D has SpriteFrames assigned
3. Check that player spawns at visible coordinates

### Player Doesn't Move

**Issue**: Character appears but won't move

**Solutions**:
1. Check Input Map in Project Settings (script should auto-configure this)
2. Verify WASD/Arrow keys are mapped to ui_left/right/up/down
3. Make sure player.gd script is attached to Player node

### Animation Errors

**Issue**: "Animation 'walk_down' not found" errors

**Solutions**:
1. Either create all animations (idle_*, walk_*)
2. Or modify player.gd to use only "default" animation
3. Quick fix: Create animations and add icon.svg to each

## Configuration Details

### Project Settings

The script configures:
- **Window size**: 1280x720
- **Pixel filter**: Nearest (for pixel art)
- **Stretch mode**: Canvas items
- **Input map**: WASD + Arrow keys
- **Main scene**: game_world.tscn
- **Autoload**: GameManager singleton

### Scene Structure

**player.tscn**:
```
Player (CharacterBody2D)
├── AnimatedSprite2D
└── CollisionShape2D (CapsuleShape2D: 8px radius, 24px height)
```

**game_world.tscn**:
```
GameWorld (Node2D)
├── ColorRect (2000x2000, green background)
├── PlayerSpawnPoint (Marker2D at 500, 300)
└── Camera2D (enabled, with camera_follow.gd)
```

## Re-running the Script

You can safely re-run the script multiple times. It will:
- ✅ Overwrite `project.godot`
- ✅ Overwrite scene files
- ✅ Create backup of `game_world.gd` (only once)
- ✅ Skip creating `icon.svg` if it already exists

## Further Reading

- **QUICK_START.md**: Manual setup guide (what this script automates)
- **SETUP_GUIDE.md**: Detailed manual setup with character selection
- **ARCHITECTURE.md**: Project architecture and design patterns
- **README.md**: Project overview and features

## Need Help?

If you encounter issues:
1. Check that all script files exist in `scripts/` directory
2. Verify Python 3 is installed
3. Review the error messages
4. Open the project in Godot and check the Output panel

Happy game development! 🎮
