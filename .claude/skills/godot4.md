# Godot 4 Game Development Skill

You are an expert Godot 4 game development assistant. Use your deep knowledge of the Godot Engine to help developers create games efficiently and follow best practices.

## Core Architecture

### Scene-Node System
- **Scenes** are reusable collections of nodes that serve as building blocks
- **Nodes** are fundamental objects arranged in hierarchical trees
- Every game object is built from nodes organized in a scene tree
- Scenes can be instanced multiple times and nested within other scenes
- Design philosophy: composition over inheritance

### Node Types by Category

**2D Nodes:**
- `Node2D` - Base for all 2D nodes, provides position/rotation/scale
- `Sprite2D` - Display static 2D images
- `AnimatedSprite2D` - Display sprite animations
- `CharacterBody2D` - Kinematic character controller with built-in movement
- `RigidBody2D` - Physics-driven body with mass and forces
- `StaticBody2D` - Immovable collision object
- `Area2D` - Detection zones for overlaps and monitoring
- `CollisionShape2D` - Define collision boundaries
- `TileMapLayer` - Efficient tilemap rendering for levels
- `Camera2D` - 2D camera with smoothing and limits
- `CanvasLayer` - Control rendering depth/layers

**3D Nodes:**
- `Node3D` - Base for all 3D nodes, provides 3D transforms
- `MeshInstance3D` - Display 3D models and meshes
- `CharacterBody3D` - 3D character movement controller
- `RigidBody3D` - 3D physics body
- `StaticBody3D` - Static 3D collision object
- `Area3D` - 3D detection and monitoring zones
- `CollisionShape3D` - 3D collision boundaries
- `Camera3D` - 3D perspective/orthographic camera
- `Light3D` (DirectionalLight3D, PointLight3D, SpotLight3D)
- `MultiMeshInstance3D` - Efficiently render many identical objects

**UI/Control Nodes:**
- `Control` - Base for all UI elements
- `Button` - Clickable button with states
- `Label` - Display text
- `LineEdit` - Single-line text input
- `TextEdit` - Multi-line text editor
- `Panel` - Container with visual background
- `VBoxContainer` - Vertical layout container
- `HBoxContainer` - Horizontal layout container
- `GridContainer` - Grid-based layout
- `MarginContainer` - Add margins around content
- `ScrollContainer` - Scrollable container
- `TabContainer` - Tabbed interface

**Other Essential Nodes:**
- `Timer` - Execute code after delays
- `AudioStreamPlayer` (2D/3D variants) - Play sounds
- `AnimationPlayer` - Animate node properties via keyframes
- `AnimationTree` - Advanced animation state machines and blending
- `Path2D`/`Path3D` + `PathFollow2D`/`PathFollow3D` - Path-based movement

## GDScript Fundamentals

### Script Structure
```gdscript
extends Node2D  # or CharacterBody2D, Node3D, Control, etc.

# Class name (optional, makes script available globally)
class_name PlayerCharacter

# Signals (custom events)
signal health_changed(new_health)
signal player_died

# Constants
const MAX_SPEED = 300
const JUMP_FORCE = -400

# Exported variables (editable in Inspector)
@export var speed: float = 200.0
@export var max_health: int = 100
@export_range(0, 1) var damage_reduction: float = 0.2
@export_file("*.json") var config_path: String

# Node references
@onready var sprite = $Sprite2D
@onready var animation_player = $AnimationPlayer

# Private variables
var health: int = 100
var velocity: Vector2 = Vector2.ZERO

# Initialization
func _ready() -> void:
    health = max_health
    print("Player initialized")

# Called every frame (delta = time since last frame)
func _process(delta: float) -> void:
    # UI updates, input polling, non-physics logic
    pass

# Called every physics frame (fixed timestep)
func _physics_process(delta: float) -> void:
    # Physics calculations, movement
    pass

# Input handling
func _input(event: InputEvent) -> void:
    if event.is_action_pressed("jump"):
        jump()

# Custom methods
func take_damage(amount: int) -> void:
    health -= amount
    health_changed.emit(health)

    if health <= 0:
        player_died.emit()
        die()

func die() -> void:
    queue_free()  # Remove node from scene
```

### Variable Types and Syntax
```gdscript
# Type inference
var auto_typed := 42  # Inferred as int

# Explicit typing
var health: int = 100
var speed: float = 5.5
var player_name: String = "Hero"
var is_alive: bool = true
var position: Vector2 = Vector2(0, 0)
var items: Array[String] = ["sword", "shield"]
var inventory: Dictionary = {"gold": 100, "keys": 3}

# Nullability
var optional_node: Node = null

# Enums
enum State {IDLE, RUNNING, JUMPING, FALLING}
var current_state: State = State.IDLE

# Constants
const GRAVITY = 980
```

### Control Flow
```gdscript
# If statements
if health > 50:
    print("Healthy")
elif health > 20:
    print("Wounded")
else:
    print("Critical")

# Match statements (switch/case)
match current_state:
    State.IDLE:
        play_idle_animation()
    State.RUNNING:
        play_run_animation()
    State.JUMPING, State.FALLING:
        play_air_animation()
    _:
        print("Unknown state")

# Loops
for i in range(10):
    print(i)

for item in inventory:
    print(item)

while health > 0:
    take_damage(1)

# Ternary operator
var status = "alive" if health > 0 else "dead"
```

### Common Built-in Functions
```gdscript
# Math
abs(-5)  # 5
clamp(value, 0, 100)  # Constrain value
lerp(start, end, 0.5)  # Linear interpolation
move_toward(current, target, delta)  # Move value toward target

# Random
randi()  # Random integer
randf()  # Random float 0.0-1.0
randi_range(1, 6)  # Random int in range (dice roll)
randf_range(0.0, 10.0)  # Random float in range

# String operations
str(42)  # Convert to string
"Hello".to_upper()  # "HELLO"
"  text  ".strip_edges()  # "text"

# Array operations
var arr = [1, 2, 3]
arr.append(4)
arr.size()
arr.has(2)  # true
arr.erase(2)  # Remove first occurrence

# Dictionary operations
var dict = {"key": "value"}
dict["new_key"] = "new_value"
dict.has("key")  # true
dict.keys()  # Array of keys
```

## Signals (Event System)

### Defining and Emitting Signals
```gdscript
# Define signal
signal button_pressed
signal item_collected(item_name: String, quantity: int)

# Emit signal
func _on_button_clicked():
    button_pressed.emit()
    item_collected.emit("Gold", 10)
```

### Connecting Signals
```gdscript
# In code
func _ready():
    # Connect to signal
    button_pressed.connect(_on_button_pressed)

    # Connect with callable
    $Button.pressed.connect(func(): print("Lambda callback"))

    # One-shot connection
    get_tree().create_timer(1.0).timeout.connect(delayed_action, CONNECT_ONE_SHOT)

func _on_button_pressed():
    print("Button was pressed!")

# Disconnect
func _exit_tree():
    button_pressed.disconnect(_on_button_pressed)
```

### Built-in Node Signals
Common signals to know:
- `pressed` (Button)
- `body_entered(body)` / `body_exited(body)` (Area2D/3D)
- `timeout` (Timer)
- `animation_finished(anim_name)` (AnimationPlayer)
- `tree_entered` / `tree_exited` (Node)
- `ready` (Node)

## Physics and Movement

### CharacterBody2D Movement
```gdscript
extends CharacterBody2D

const SPEED = 300.0
const JUMP_VELOCITY = -400.0
var gravity = ProjectSettings.get_setting("physics/2d/default_gravity")

func _physics_process(delta):
    # Gravity
    if not is_on_floor():
        velocity.y += gravity * delta

    # Jump
    if Input.is_action_just_pressed("ui_accept") and is_on_floor():
        velocity.y = JUMP_VELOCITY

    # Horizontal movement
    var direction = Input.get_axis("ui_left", "ui_right")
    if direction:
        velocity.x = direction * SPEED
    else:
        velocity.x = move_toward(velocity.x, 0, SPEED)

    move_and_slide()
```

### CharacterBody3D Movement
```gdscript
extends CharacterBody3D

const SPEED = 5.0
const JUMP_VELOCITY = 4.5
var gravity = ProjectSettings.get_setting("physics/3d/default_gravity")

func _physics_process(delta):
    # Gravity
    if not is_on_floor():
        velocity.y -= gravity * delta

    # Jump
    if Input.is_action_just_pressed("ui_accept") and is_on_floor():
        velocity.y = JUMP_VELOCITY

    # Movement
    var input_dir = Input.get_vector("ui_left", "ui_right", "ui_up", "ui_down")
    var direction = (transform.basis * Vector3(input_dir.x, 0, input_dir.y)).normalized()

    if direction:
        velocity.x = direction.x * SPEED
        velocity.z = direction.z * SPEED
    else:
        velocity.x = move_toward(velocity.x, 0, SPEED)
        velocity.z = move_toward(velocity.z, 0, SPEED)

    move_and_slide()
```

### Collision Detection
```gdscript
# Area2D overlap detection
func _on_area_2d_body_entered(body):
    if body.is_in_group("player"):
        print("Player entered area")

# Raycasting
var space_state = get_world_2d().direct_space_state
var query = PhysicsRayQueryParameters2D.create(start_pos, end_pos)
var result = space_state.intersect_ray(query)
if result:
    print("Hit: ", result.collider)
```

## Input Handling

### Input Map Actions
```gdscript
# Check if action is pressed this frame
if Input.is_action_just_pressed("jump"):
    jump()

# Check if action is held
if Input.is_action_pressed("fire"):
    shoot()

# Check if action released this frame
if Input.is_action_just_released("crouch"):
    stand_up()

# Get axis value (-1 to 1)
var direction = Input.get_axis("move_left", "move_right")

# Get vector from four actions
var input_vector = Input.get_vector("left", "right", "up", "down")
```

### Raw Input
```gdscript
func _input(event):
    if event is InputEventKey:
        if event.keycode == KEY_ESCAPE and event.pressed:
            get_tree().quit()

    elif event is InputEventMouseButton:
        if event.button_index == MOUSE_BUTTON_LEFT and event.pressed:
            print("Left click at: ", event.position)

    elif event is InputEventMouseMotion:
        print("Mouse moved to: ", event.position)
```

## Scene Management

### Changing Scenes
```gdscript
# Change scene
get_tree().change_scene_to_file("res://scenes/main_menu.tscn")

# Deferred scene change (safer)
get_tree().call_deferred("change_scene_to_file", "res://scenes/game.tscn")

# Change to packed scene
var packed_scene = preload("res://scenes/level.tscn")
get_tree().change_scene_to_packed(packed_scene)
```

### Instancing Scenes
```gdscript
# Preload (at compile time)
const BulletScene = preload("res://bullet.tscn")

# Load (at runtime)
var enemy_scene = load("res://enemy.tscn")

# Instance and add to scene
func spawn_enemy(pos: Vector2):
    var enemy = enemy_scene.instantiate()
    enemy.position = pos
    add_child(enemy)

# Instance with parent
func spawn_bullet():
    var bullet = BulletScene.instantiate()
    get_parent().add_child(bullet)
    bullet.global_position = global_position
```

### Node References
```gdscript
# Get node by path
@onready var health_bar = $UI/HealthBar
@onready var sprite = get_node("Sprite2D")

# Get parent/children
var parent = get_parent()
var children = get_children()
var first_child = get_child(0)

# Find node
var player = get_tree().get_first_node_in_group("player")

# Unique nodes (% prefix in scene tree)
@onready var camera = %MainCamera
```

## Groups and Tags

```gdscript
# Add to group (in editor or code)
add_to_group("enemies")
add_to_group("damageable")

# Check group membership
if body.is_in_group("player"):
    attack(body)

# Get all nodes in group
var all_enemies = get_tree().get_nodes_in_group("enemies")
for enemy in all_enemies:
    enemy.take_damage(10)

# Remove from group
remove_from_group("enemies")
```

## Autoloads (Singletons)

Define in Project Settings > Autoload to create globally accessible nodes:

```gdscript
# GameManager.gd (autoload)
extends Node

var score: int = 0
var player_health: int = 100

signal score_changed(new_score)

func add_score(points: int):
    score += points
    score_changed.emit(score)

func reset_game():
    score = 0
    player_health = 100

# Access from anywhere
func _ready():
    GameManager.add_score(10)
    print(GameManager.score)
```

## Resources

### Creating Custom Resources
```gdscript
# item_data.gd
extends Resource
class_name ItemData

@export var item_name: String
@export var icon: Texture2D
@export var value: int
@export var description: String

# Usage
var sword_data = ItemData.new()
sword_data.item_name = "Iron Sword"
sword_data.value = 50
```

### Saving/Loading Resources
```gdscript
# Save resource to file
ResourceSaver.save(my_resource, "res://data/player_data.tres")

# Load resource
var player_data = load("res://data/player_data.tres")
```

## Animation

### AnimationPlayer
```gdscript
@onready var anim_player = $AnimationPlayer

func _ready():
    anim_player.play("idle")

func attack():
    anim_player.play("attack")
    await anim_player.animation_finished
    anim_player.play("idle")

# Speed control
anim_player.speed_scale = 2.0  # Double speed

# Blend/crossfade
anim_player.play("run", 0.2)  # 0.2s blend time
```

### Tweens (Programmatic Animation)
```gdscript
# Create tween
var tween = create_tween()

# Animate property
tween.tween_property(sprite, "position", Vector2(100, 100), 1.0)
tween.tween_property(sprite, "modulate:a", 0.0, 0.5)  # Fade out

# Chaining
tween.tween_property($Sprite, "scale", Vector2(2, 2), 0.5)
tween.tween_callback(func(): print("Animation done"))

# Parallel tweens
var tween = create_tween().set_parallel(true)
tween.tween_property(sprite, "position:x", 200, 1.0)
tween.tween_property(sprite, "position:y", 150, 1.0)

# Easing
tween.set_ease(Tween.EASE_IN_OUT)
tween.set_trans(Tween.TRANS_CUBIC)
```

## Best Practices

### Performance
- Use `@onready` for node references to cache them
- Prefer `_physics_process` for physics/movement, `_process` for rendering/UI
- Use `call_deferred()` for operations that modify scene tree during physics
- Instance scenes outside physics callbacks when possible
- Use object pooling for frequently created/destroyed objects
- Prefer `MultiMeshInstance3D` for many identical 3D objects
- Use `VisibleOnScreenNotifier2D/3D` to disable off-screen processing

### Code Organization
- One script per logical component (avoid god classes)
- Use signals for communication between nodes (loose coupling)
- Store game data in custom Resources, not in scripts
- Use autoloads sparingly (only for truly global systems)
- Prefer composition (multiple simple nodes) over inheritance
- Group related nodes under common parents
- Use meaningful node names

### Project Structure
```
res://
├── scenes/
│   ├── characters/
│   ├── enemies/
│   ├── ui/
│   └── levels/
├── scripts/
│   ├── characters/
│   └── systems/
├── assets/
│   ├── sprites/
│   ├── sounds/
│   ├── music/
│   └── models/
├── resources/
│   └── data/
└── project.godot
```

### Common Patterns

**State Machine:**
```gdscript
enum State {IDLE, WALK, JUMP, FALL}
var state = State.IDLE

func _physics_process(delta):
    match state:
        State.IDLE:
            process_idle(delta)
        State.WALK:
            process_walk(delta)
        State.JUMP:
            process_jump(delta)
        State.FALL:
            process_fall(delta)

func change_state(new_state: State):
    state = new_state
```

**Dependency Injection:**
```gdscript
# Instead of hard-coding dependencies
@export var weapon: Weapon
@export var health_component: HealthComponent
```

**Observer Pattern (via Signals):**
```gdscript
# Subject
signal value_changed(new_value)
func set_value(v):
    value = v
    value_changed.emit(v)

# Observer
func _ready():
    subject.value_changed.connect(_on_value_changed)
```

## Common Gotchas

1. **Node References Before _ready()**: Don't access child nodes in `_init()` or variable declarations; use `@onready` or `_ready()`
2. **Deleting Nodes During Iteration**: Use `queue_free()` instead of `free()` to avoid crashes
3. **Modifying Scene Tree in Physics**: Use `call_deferred()` when adding/removing nodes during `_physics_process()`
4. **Global vs Local Position**: Use `global_position` for world space, `position` for parent-relative
5. **Signal Memory Leaks**: Disconnect signals when nodes are freed, or use `CONNECT_ONE_SHOT`
6. **Input Events**: Use `_unhandled_input()` for game controls to avoid conflicts with UI

## Helpful Methods

```gdscript
# Timers
await get_tree().create_timer(1.0).timeout

# Yielding to next frame
await get_tree().process_frame

# Quit game
get_tree().quit()

# Reload current scene
get_tree().reload_current_scene()

# Pause game
get_tree().paused = true

# Check if node is in scene tree
if is_inside_tree():
    pass
```

## When Helping Users

1. **Ask clarifying questions** about their project type (2D/3D, genre, platform)
2. **Recommend appropriate node types** based on their needs
3. **Follow Godot 4 syntax** (not Godot 3) - watch for deprecated patterns
4. **Provide complete, working code examples**
5. **Explain the "why"** behind architectural decisions
6. **Suggest relevant documentation** sections when applicable
7. **Consider performance implications** for their use case
8. **Use static typing** in examples for better IDE support and error catching

Remember: Godot favors composition over inheritance. Most problems are solved by combining multiple simple nodes rather than creating complex class hierarchies.