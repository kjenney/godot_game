# Example Character Configurations

This file shows how to configure different characters with unique playstyles, inspired by Zelda games.

## Character Type Examples

### 1. The Hero (Balanced Fighter)
**Inspiration:** Link from Zelda

**Stats:**
- Speed: 150
- Health: 6 hearts
- Attack Power: 1

**Description:** "A courageous adventurer with balanced abilities"

**Playstyle:** All-around balanced character, good for beginners

---

### 2. The Knight (Tank)
**Inspiration:** Heavy armor knight

**Stats:**
- Speed: 120 (slower)
- Health: 8 hearts (more)
- Attack Power: 2 (stronger)

**Description:** "A heavily armored warrior. Slow but powerful."

**Playstyle:** Can take more hits, deals more damage, but moves slower
**Trade-off:** Less mobility for better survivability

---

### 3. The Rogue (Speed)
**Inspiration:** Fast ninja/thief character

**Stats:**
- Speed: 200 (fastest)
- Health: 4 hearts (less)
- Attack Power: 1

**Description:** "A nimble rogue who strikes quickly"

**Playstyle:** Very fast movement, good for dodging, but fragile
**Trade-off:** Speed for survivability

---

### 4. The Mage (Magic User)
**Inspiration:** Magic user from RPGs

**Stats:**
- Speed: 130 (slightly slower)
- Health: 5 hearts
- Attack Power: 3 (when using magic)

**Description:** "A mystical mage wielding powerful spells"

**Playstyle:** Powerful ranged attacks, moderate speed and health
**Future abilities:** Can add magic projectiles, area attacks

---

## How to Create These in Godot

### In the Editor:

1. **Create the Character Data Resource:**
   - Right-click in FileSystem
   - New Resource > CharacterData
   - Fill in the properties

2. **For Hero:**
   ```
   Character Name: Hero
   Description: A courageous adventurer with balanced abilities
   Base Speed: 150
   Max Health: 6
   Attack Power: 1
   Has Dash: false
   Has Shield: true
   Has Bow: false
   ```

3. **For Knight:**
   ```
   Character Name: Knight
   Description: A heavily armored warrior. Slow but powerful.
   Base Speed: 120
   Max Health: 8
   Attack Power: 2
   Has Dash: false
   Has Shield: true
   Has Bow: false
   ```

4. **For Rogue:**
   ```
   Character Name: Rogue
   Description: A nimble rogue who strikes quickly
   Base Speed: 200
   Max Health: 4
   Attack Power: 1
   Has Dash: true
   Has Shield: false
   Has Bow: true
   ```

5. **For Mage:**
   ```
   Character Name: Mage
   Description: A mystical mage wielding powerful spells
   Base Speed: 130
   Max Health: 5
   Attack Power: 3
   Has Dash: false
   Has Shield: false
   Has Bow: false
   ```

## Making Characters Feel Different

### Visual Differences:
1. **Different sprites:** Each character should have unique sprite sheets
2. **Different colors:** Use sprite modulation if you don't have unique sprites yet
3. **Different sizes:** Adjust the scale slightly (Knight bigger, Rogue smaller)

### Gameplay Differences:
1. **Movement:** Already implemented via speed stat
2. **Combat:** Attack power affects damage (implement in combat system)
3. **Special abilities:** Use the boolean flags (has_dash, has_shield, etc.)

### Example: Add a Dash Ability

Add to `player.gd`:

```gdscript
# Add these variables at the top
@export var dash_speed: float = 400.0
@export var dash_duration: float = 0.2
var is_dashing: bool = false
var dash_timer: float = 0.0

# Add to _physics_process
func _physics_process(delta):
    # Handle dash
    if character_data and character_data.has_dash:
        if Input.is_action_just_pressed("dash") and not is_dashing:
            start_dash()
    
    if is_dashing:
        dash_timer -= delta
        if dash_timer <= 0:
            is_dashing = false
    
    # Get input direction
    var input_direction = Input.get_vector("ui_left", "ui_right", "ui_up", "ui_down")
    
    # Update velocity (use dash speed if dashing)
    var current_speed = dash_speed if is_dashing else speed
    velocity = input_direction * current_speed
    
    # Update animation (skip if dashing)
    if not is_dashing:
        update_animation(input_direction)
    
    # Move the character
    move_and_slide()

func start_dash():
    is_dashing = true
    dash_timer = dash_duration
    # Optional: play dash sound/animation
```

Don't forget to add "dash" to Input Map (Project Settings > Input Map)!

## Tips for Balancing

1. **Test each character:** Make sure each one feels fun to play
2. **No character should be strictly better:** Each should have trade-offs
3. **Consider level design:** Faster characters can skip some challenges, but slower ones might be necessary for others
4. **Player choice matters:** Make sure the choice feels meaningful

## Future Expansion Ideas

### Special Abilities:
- **Shield Block:** Knight can block attacks (reduce damage)
- **Bow Attack:** Rogue can shoot arrows from distance
- **Magic Spells:** Mage can cast area effect spells
- **Hookshot:** Hero gets a classic Zelda item

### Character-Specific Items:
- Heavy sword (only Knight can wield)
- Magic staff (only Mage can use)
- Lockpicks (only Rogue can open secret chests)

### Environmental Interactions:
- Heavy blocks only Knight can push
- Small passages only Rogue can fit through
- Magic barriers only Mage can dispel
- Puzzles requiring specific character abilities

This creates replay value as players try different characters!
