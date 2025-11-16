extends Camera2D

# How smoothly the camera follows (higher = smoother but laggier)
@export var follow_smoothness: float = 5.0

# Optional: set boundaries for the camera
@export var use_limits: bool = false
@export var limit_left_value: int = 0
@export var limit_top_value: int = 0
@export var limit_right_value: int = 1000
@export var limit_bottom_value: int = 1000

var player: Node2D = null

func _ready():
	# Wait one frame for player to spawn
	await get_tree().process_frame
	
	# Find the player (assuming it has a unique group or class_name)
	player = find_player()
	
	# Set camera limits if enabled
	if use_limits:
		limit_left = limit_left_value
		limit_top = limit_top_value
		limit_right = limit_right_value
		limit_bottom = limit_bottom_value

func find_player() -> Node2D:
	# Try to find player by class name
	for node in get_tree().get_nodes_in_group("player"):
		return node
	
	# Alternative: search for Player type
	var players = get_tree().get_nodes_in_group("player")
	if players.size() > 0:
		return players[0]
	
	# Last resort: find any CharacterBody2D
	var root = get_tree().root
	for child in root.get_children():
		var player_node = child.find_child("Player", true, false)
		if player_node:
			return player_node
	
	return null

func _physics_process(delta):
	if player:
		# Smoothly interpolate camera position toward player
		global_position = global_position.lerp(player.global_position, follow_smoothness * delta)
