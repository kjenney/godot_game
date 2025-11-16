extends Node2D

# Reference to the player scene
@export var player_scene: PackedScene

# Spawn point for the player
@onready var spawn_point = $PlayerSpawnPoint

func _ready():
	# FOR TESTING: Auto-create a default character if none selected
	if not GameManager.get_character():
		var test_character = CharacterData.new()
		test_character.character_name = "Test Hero"
		test_character.base_speed = 150.0
		test_character.max_health = 6
		test_character.attack_power = 1
		GameManager.set_character(test_character)
		print("Auto-created test character for quick testing")

	spawn_player()

func spawn_player():
	if not player_scene:
		push_error("Player scene not assigned!")
		return

	# Get the selected character from GameManager
	var selected_character = GameManager.get_character()

	if not selected_character:
		push_warning("No character selected! Using default.")

	# Instantiate the player
	var player = player_scene.instantiate()

	# Set the character data
	if selected_character and player.has_method("load_character"):
		player.load_character(selected_character)

	# Position the player at spawn point
	if spawn_point:
		player.position = spawn_point.position

	# Add player to the scene
	add_child(player)

	print("Player spawned with character: ", selected_character.character_name if selected_character else "Default")
