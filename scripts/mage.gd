extends PlayerBase
class_name Mage

func _ready():
	# Mage stats - balanced, ranged combat
	character_name = "Mage"
	base_speed = 190.0
	max_health = 100
	attack_damage = 8  # Lower melee, but will have spells
	
	super._ready()  # Call parent _ready()

# Mage special ability (for future implementation)
func special_ability():
	print("Mage casts Fireball!")
	# TODO: Implement fireball projectile
