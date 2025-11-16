# Zelda-Style Game Setup Guide - Godot 4

## Overview
This guide will help you create a top-down Zelda-style game with multiple playable characters.

## Project Structure

```
res://
├── scripts/
│   ├── player.gd
│   ├── character_data.gd
│   ├── game_manager.gd
│   ├── character_selection.gd
│   └── game_world.gd
├── scenes/
│   ├── player.tscn
│   ├── character_selection.tscn
│   └── game_world.tscn
├── characters/
│   ├── hero_data.tres
│   ├── knight_data.tres
│   └── mage_data.tres
└── sprites/
    ├── hero/
    ├── knight/
    └── mage/
```

## Step-by-Step Setup

### 1. Setup GameManager Autoload

1. Go to **Project > Project Settings > Autoload**
2. Click the folder icon and select `game_manager.gd`
3. Set the Node Name to `GameManager`
4. Click **Add**

### 2. Create the Player Scene

1. Create a new scene (Scene > New Scene)
2. Add **CharacterBody2D** as root node, rename to "Player"
3. Add these child nodes:
   - **AnimatedSprite2D** (for character sprite)
   - **CollisionShape2D** (set shape to CapsuleShape2D)
4. Attach the `player.gd` script to the Player node
5. Save as `res://scenes/player.tscn`

### 3. Setup Character Animations

For each character you want to add, create a SpriteFrames resource:

1. Select the **AnimatedSprite2D** node
2. In Inspector, click **Sprite Frames > New SpriteFrames**
3. Click on the SpriteFrames to open the animation editor
4. Create these animations (click "Add Animation"):
   - `idle_down`
   - `idle_up`
   - `idle_left`
   - `idle_right`
   - `walk_down`
   - `walk_up`
   - `walk_left`
   - `walk_right`
5. For each animation, add sprite frames by clicking the "Add frames from a Sprite Sheet" button
6. Save the SpriteFrames (right-click > Save As) to `res://characters/hero_frames.tres`

**Simple Starting Point:** If you don't have sprites yet:
- Use the Godot icon or simple colored squares
- Use the same frame for all directions initially
- Add proper sprites later

### 4. Create Character Data Resources

1. In FileSystem, right-click in the `characters/` folder
2. Select **New Resource**
3. Search for "CharacterData" and select it
4. Configure the character properties:
   - Character Name: "Hero"
   - Base Speed: 150
   - Max Health: 6
   - Attack Power: 1
   - Sprite Frames: (assign your saved SpriteFrames)
5. Save as `res://characters/hero_data.tres`

Repeat this process for each character (Knight, Mage, etc.) with different stats.

### 5. Create Character Selection Scene

1. Create a new scene with **Control** as root node
2. Add this structure:
   ```
   Control (CharacterSelection)
   └── VBoxContainer
       ├── Label (CharacterName)
       ├── Label (Description)
       ├── CenterContainer (CharacterDisplay)
       │   └── TextureRect (CharacterSprite)
       ├── Label (Stats)
       └── HBoxContainer (Buttons)
           ├── Button (Previous) - text: "< Previous"
           ├── Button (Select) - text: "SELECT"
           └── Button (Next) - text: "Next >"
   ```
3. Attach `character_selection.gd` to the root Control node
4. In Inspector, add your character data resources to the "Characters" array
5. Connect button signals:
   - Previous button → `previous_character()` method
   - Select button → `select_character()` method
   - Next button → `next_character()` method
6. Save as `res://scenes/character_selection.tscn`

### 6. Create Game World Scene

1. Create a new scene with **Node2D** as root
2. Add these nodes:
   ```
   Node2D (GameWorld)
   ├── TileMap (for level design - optional for now)
   ├── Marker2D (PlayerSpawnPoint) - position at (500, 300)
   └── Camera2D (will follow player)
   ```
3. Attach `game_world.gd` to the root Node2D
4. In Inspector, assign the Player Scene to the `player_scene` export variable
5. For the Camera2D:
   - Enable "Enabled"
   - You can attach this simple script to make it follow the player:
   ```gdscript
   extends Camera2D
   
   @export var follow_smoothness: float = 5.0
   var player: Node2D
   
   func _ready():
       await get_tree().process_frame
       player = get_tree().get_first_node_in_group("player")
   
   func _physics_process(delta):
       if player:
           global_position = global_position.lerp(player.global_position, follow_smoothness * delta)
   ```
6. Save as `res://scenes/game_world.tscn`

### 7. Setup Input Actions

Make sure these input actions exist (Project > Project Settings > Input Map):
- `ui_left` (Left arrow / A)
- `ui_right` (Right arrow / D)
- `ui_up` (Up arrow / W)
- `ui_down` (Down arrow / S)
- `ui_accept` (Enter / Space)

These should already exist by default in Godot.

### 8. Set Starting Scene

1. Go to **Project > Project Settings > Application > Run**
2. Set "Main Scene" to `res://scenes/character_selection.tscn`

### 9. Test Your Game!

Press **F5** to run the project:
1. You should see the character selection screen
2. Use Left/Right arrows to browse characters
3. Press Enter to select a character
4. The game world should load with your chosen character
5. Use WASD or arrow keys to move around

## Quick Test Version (Minimal Setup)

If you want to test quickly without all the UI:

1. Create a simple test scene with just the game world
2. In the Player node, manually assign a CharacterData resource
3. Skip the character selection for now
4. Just test movement

## Adding More Characters

To add a new character:

1. Create new sprite sheets (or use placeholder sprites)
2. Create a new SpriteFrames resource with all 8 animations
3. Create a new CharacterData resource:
   - Set unique name, description, and stats
   - Assign the SpriteFrames
   - Optionally add an icon
4. Add the CharacterData to the Characters array in character_selection.tscn

## Next Steps (Future Improvements)

- Add enemies and combat
- Add collectible items (hearts, rupees)
- Add sword attack animations
- Add dungeons and puzzles
- Add NPCs and dialogue
- Add inventory system
- Add multiple rooms/scenes

## Troubleshooting

**Player not spawning:**
- Check that GameWorld has player_scene assigned
- Make sure PlayerSpawnPoint exists
- Check console for errors

**No animations playing:**
- Make sure AnimatedSprite2D has SpriteFrames assigned
- Check that animation names match exactly (case-sensitive)
- Verify frames were added to animations

**Character not loading:**
- Make sure GameManager is set up as an Autoload
- Check that character_selection.gd has characters in the array
- Verify you called `select_character()` before loading game_world

**Controls not working:**
- Check Input Map settings
- Make sure _physics_process is not overridden incorrectly
- Test input with print statements

Let me know which part you'd like to implement first, and I can provide more detailed guidance!
