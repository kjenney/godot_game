# 🎮 ZELDA-STYLE GAME - SYSTEM ARCHITECTURE

## HOW THE SYSTEMS CONNECT

```
┌─────────────────────────────────────────────────────────────┐
│                     GAME FLOW                                 │
└─────────────────────────────────────────────────────────────┘

    START GAME
        │
        ▼
┌───────────────────┐
│ Character         │ ◄── Player uses arrow keys + Enter
│ Selection Screen  │     to browse and select
│                   │
│ Shows:            │
│ - Character name  │
│ - Description     │
│ - Stats           │
│ - Icon/Sprite     │
└────────┬──────────┘
         │
         │ [Player presses SELECT]
         │
         ▼
┌────────────────────┐
│  GameManager       │ ◄── Stores the selected character
│  (Singleton)       │     data for use in game
│                    │
│  • selected_char   │
└────────┬───────────┘
         │
         │ [Scene changes to test_level.tscn]
         │
         ▼
┌────────────────────┐
│  Game World        │
│  (Test Level)      │
│                    │
│  ┌──────────────┐  │
│  │   Player     │  │ ◄── Loads character data from GameManager
│  │   Instance   │  │     Applies stats and sprite
│  └──────────────┘  │
│                    │
│  • TileMap/Ground  │
│  • Obstacles       │
│  • Future: Enemies │
└────────────────────┘


┌─────────────────────────────────────────────────────────────┐
│                  CHARACTER DATA SYSTEM                        │
└─────────────────────────────────────────────────────────────┘

CharacterData Resource (.tres file)
├── Character Info
│   ├── name: String
│   └── description: String
│
├── Combat Stats
│   ├── base_speed: Float
│   ├── max_health: Int
│   └── attack_power: Int
│
├── Visual Data
│   └── sprite_frames: SpriteFrames (animations)
│
└── Abilities (Boolean flags)
    ├── has_dash
    ├── has_shield
    └── has_bow (magic)


Example Characters:
┌──────────┬──────────┬─────────┬─────────┬─────────┐
│ Property │ Warrior  │  Rogue  │  Mage   │  Notes  │
├──────────┼──────────┼─────────┼─────────┼─────────┤
│ Speed    │   180    │   220   │   160   │ Rogue = fastest │
│ Health   │    8     │    5    │    6    │ Warrior = tankiest │
│ Attack   │    2     │    1    │    1    │ Warrior = strongest │
│ Special  │  Shield  │  Dash   │  Magic  │ Unique abilities │
└──────────┴──────────┴─────────┴─────────┴─────────┘


┌─────────────────────────────────────────────────────────────┐
│                    PLAYER SCRIPT FLOW                         │
└─────────────────────────────────────────────────────────────┘

Player Node (CharacterBody2D)
│
├── _ready()
│   └── Loads CharacterData and applies stats
│
└── _physics_process(delta)
    │
    ├── 1. Get Input (WASD/Arrows)
    │   └── Creates movement vector
    │
    ├── 2. Calculate Velocity
    │   └── input × speed
    │
    ├── 3. Update Animation
    │   ├── If moving → walk animation (up/down/left/right)
    │   └── If stopped → idle animation (last direction)
    │
    └── 4. Move Character
        └── move_and_slide() - handles collision


┌─────────────────────────────────────────────────────────────┐
│                    ANIMATION SYSTEM                           │
└─────────────────────────────────────────────────────────────┘

Required Animations (8 total per character):
├── Idle Animations
│   ├── idle_up
│   ├── idle_down
│   ├── idle_left
│   └── idle_right
│
└── Walk Animations
    ├── walk_up
    ├── walk_down
    ├── walk_left
    └── walk_right


┌─────────────────────────────────────────────────────────────┐
│                   FILE ORGANIZATION                           │
└─────────────────────────────────────────────────────────────┘

scenes/
├── characters/
│   └── player.tscn          ← Player with sprite + collision
├── ui/
│   └── character_selection.tscn  ← Selection menu
└── levels/
    └── test_level.tscn      ← First playable level

scripts/
├── player.gd                ← Movement, animation, stats
├── character_data.gd        ← Character stats resource
├── character_selection.gd   ← Menu navigation
└── game_manager.gd          ← Global state (autoload)

resources/
└── characters/
    ├── warrior_data.tres    ← Warrior stats
    ├── rogue_data.tres      ← Rogue stats
    └── mage_data.tres       ← Mage stats


┌─────────────────────────────────────────────────────────────┐
│                  FUTURE ENHANCEMENTS                          │
└─────────────────────────────────────────────────────────────┘

Phase 2 - Combat:
├── Sword swing animation
├── Hitbox for attacks
├── Enemy AI
└── Damage system

Phase 3 - Abilities:
├── Warrior: Shield block
├── Rogue: Dash/dodge
└── Mage: Projectile spell

Phase 4 - UI:
├── Health hearts display
├── Ability cooldown indicator
└── Inventory system

Phase 5 - World:
├── Multiple rooms/levels
├── Doors and keys
├── Treasure chests
└── NPCs and dialogue
```

## 🎯 QUICK START CHECKLIST

- [ ] 1. Create project folders
- [ ] 2. Copy all .gd scripts to project
- [ ] 3. Setup Input Map (Project Settings)
- [ ] 4. Add GameManager to Autoload
- [ ] 5. Create 3 CharacterData resources
- [ ] 6. Create simple placeholder sprites (colored squares)
- [ ] 7. Create player.tscn scene
- [ ] 8. Create character_selection.tscn scene
- [ ] 9. Create test_level.tscn scene
- [ ] 10. Set character_selection as Main Scene
- [ ] 11. Test the game!

## 🎮 CONTROLS

**Character Selection:**
- ← → : Browse characters
- Enter/Space: Select character

**In-Game:**
- WASD / Arrow Keys: Move
- (Future) Z: Attack
- (Future) X: Special ability
