extends CharacterBody2D
class_name Player

# Character data
@export var character_data: CharacterData

# Current stats (can be modified during gameplay)
var speed: float = 150.0
var max_health: int = 6
var current_health: int = 6

# References
@onready var animated_sprite = $AnimatedSprite2D

# Movement direction (for animations)
var last_direction: Vector2 = Vector2.DOWN

func _ready():
	# Add to player group for easy reference
	add_to_group("player")
	
	# Load character data if available
	if character_data:
		load_character(character_data)
	
	# Play idle animation on start
	play_animation("idle")

func load_character(data: CharacterData):
	## Load a character's data and apply it to this player
	character_data = data
	speed = data.base_speed
	max_health = data.max_health
	current_health = data.max_health
	
	# Apply sprite frames
	if data.sprite_frames and animated_sprite:
		animated_sprite.sprite_frames = data.sprite_frames
	
	print("Loaded character: ", data.character_name)

func _physics_process(_delta):
	# Get input direction
	var input_direction = Input.get_vector("ui_left", "ui_right", "ui_up", "ui_down")
	
	# Update velocity
	velocity = input_direction * speed
	
	# Update animation
	update_animation(input_direction)
	
	# Move the character
	move_and_slide()

func update_animation(direction: Vector2):
	if direction != Vector2.ZERO:
		# Moving - store the direction for idle state
		last_direction = direction
		
		# Determine which direction animation to play
		if abs(direction.x) > abs(direction.y):
			# Horizontal movement
			if direction.x > 0:
				play_animation("walk_right")
			else:
				play_animation("walk_left")
		else:
			# Vertical movement
			if direction.y > 0:
				play_animation("walk_down")
			else:
				play_animation("walk_up")
	else:
		# Idle - use last direction
		if abs(last_direction.x) > abs(last_direction.y):
			if last_direction.x > 0:
				play_animation("idle_right")
			else:
				play_animation("idle_left")
		else:
			if last_direction.y > 0:
				play_animation("idle_down")
			else:
				play_animation("idle_up")

func play_animation(anim_name: String):
	if animated_sprite.sprite_frames.has_animation(anim_name):
		animated_sprite.play(anim_name)
