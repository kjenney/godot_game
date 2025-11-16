extends CharacterBody2D
class_name PlayerBase

# Character stats - can be overridden by specific characters
@export var character_name: String = "Hero"
@export var base_speed: float = 200.0
@export var max_health: int = 100
@export var attack_damage: int = 10

# Current state
var current_health: int
var facing_direction: Vector2 = Vector2.DOWN

# References
@onready var animated_sprite: AnimatedSprite2D = $AnimatedSprite2D

func _ready():
	current_health = max_health
	print("Character loaded: ", character_name)

func _physics_process(delta):
	handle_movement()
	handle_animation()
	move_and_slide()

func handle_movement():
	# Get input direction
	var input_direction = Input.get_vector("move_left", "move_right", "move_up", "move_down")
	
	# Set velocity
	if input_direction != Vector2.ZERO:
		velocity = input_direction * base_speed
		facing_direction = input_direction.normalized()
	else:
		velocity = velocity.move_toward(Vector2.ZERO, base_speed)

func handle_animation():
	if velocity.length() > 0:
		# Moving - determine which direction
		if abs(velocity.x) > abs(velocity.y):
			# Horizontal movement
			if velocity.x > 0:
				animated_sprite.play("walk_right")
			else:
				animated_sprite.play("walk_left")
		else:
			# Vertical movement
			if velocity.y > 0:
				animated_sprite.play("walk_down")
			else:
				animated_sprite.play("walk_up")
	else:
		# Idle - face last direction
		if abs(facing_direction.x) > abs(facing_direction.y):
			if facing_direction.x > 0:
				animated_sprite.play("idle_right")
			else:
				animated_sprite.play("idle_left")
		else:
			if facing_direction.y > 0:
				animated_sprite.play("idle_down")
			else:
				animated_sprite.play("idle_up")

func take_damage(amount: int):
	current_health -= amount
	print(character_name, " took ", amount, " damage. Health: ", current_health)
	if current_health <= 0:
		die()

func die():
	print(character_name, " has died!")
	# TODO: Add death animation and respawn logic
	queue_free()
