extends Node

# The currently selected character
var selected_character: CharacterData = null

# List of all available characters
var available_characters: Array[CharacterData] = []

func _ready():
	# This will be a singleton/autoload
	pass

func set_character(character: CharacterData):
	## Set the selected character
	selected_character = character
	print("Selected character: ", character.character_name)

func get_character() -> CharacterData:
	## Get the currently selected character
	return selected_character
