extends PlayerBase
class_name Rogue

func _ready():
	# Rogue stats - fast but fragile
	character_name = "Rogue"
	base_speed = 250.0
	max_health = 80
	attack_damage = 12
	
	super._ready()  # Call parent _ready()

# Rogue special ability (for future implementation)
func special_ability():
	print("Rogue uses Dash!")
	# TODO: Implement dash ability
	velocity = facing_direction * base_speed * 2.0
