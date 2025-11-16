extends PlayerBase
class_name Warrior

func _ready():
	# Warrior stats - high health, moderate speed
	character_name = "Warrior"
	base_speed = 180.0
	max_health = 150
	attack_damage = 15
	
	super._ready()  # Call parent _ready()

# Warrior special ability (for future implementation)
func special_ability():
	print("Warrior uses Shield Bash!")
	# TODO: Implement shield bash attack
