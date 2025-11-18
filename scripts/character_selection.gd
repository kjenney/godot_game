extends Control

# List of available characters
@export var characters: Array[CharacterData] = []

# Currently selected index
var current_index: int = 0

# UI References (assign these in the editor)
@onready var character_name_label = $VBoxContainer/CharacterName
@onready var character_description = $VBoxContainer/Description
@onready var character_sprite = $VBoxContainer/CharacterDisplay/CharacterSprite
@onready var stats_label = $VBoxContainer/Stats

func _ready():
	update_display()

func _input(event):
	if event.is_action_pressed("ui_left"):
		previous_character()
	elif event.is_action_pressed("ui_right"):
		next_character()
	elif event.is_action_pressed("ui_accept"):
		select_character()

func next_character():
	current_index = (current_index + 1) % characters.size()
	update_display()

func previous_character():
	current_index = (current_index - 1 + characters.size()) % characters.size()
	update_display()

func update_display():
	if characters.is_empty():
		push_warning("No characters available!")
		return
	
	var character = characters[current_index]
	
	# Update UI elements
	if character_name_label:
		character_name_label.text = character.character_name
	
	if character_description:
		character_description.text = character.description
	
	if character_sprite and character.icon:
		character_sprite.texture = character.icon
	
	if stats_label:
		stats_label.text = "Speed: %d\nHealth: %d\nAttack: %d" % [
			character.base_speed,
			character.max_health,
			character.attack_power
		]

func select_character():
	if characters.is_empty():
		return
	
	# Set the selected character in the game manager
	GameManager.set_character(characters[current_index])

	# Load the main game scene
	get_tree().change_scene_to_file("res://scenes/levels/test_level.tscn")
