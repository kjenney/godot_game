extends Resource
class_name CharacterData

# Character information
@export var character_name: String = "Hero"
@export var description: String = "A brave adventurer"

# Character stats
@export var base_speed: float = 150.0
@export var max_health: int = 6
@export var attack_power: int = 1

# Visual data
@export var sprite_frames: SpriteFrames

# Special abilities (for future expansion)
@export var has_dash: bool = false
@export var has_shield: bool = false
@export var has_bow: bool = false

# Character icon for selection screen
@export var icon: Texture2D
