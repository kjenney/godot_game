extends Node

# Helper functions to create default character data for testing

static func create_hero() -> CharacterData:
	var hero = CharacterData.new()
	hero.character_name = "Hero"
	hero.description = "Balanced fighter"
	hero.base_speed = 150.0
	hero.max_health = 6
	hero.attack_power = 1
	return hero

static func create_knight() -> CharacterData:
	var knight = CharacterData.new()
	knight.character_name = "Knight"
	knight.description = "Slow but strong"
	knight.base_speed = 120.0
	knight.max_health = 8
	knight.attack_power = 2
	return knight

static func create_rogue() -> CharacterData:
	var rogue = CharacterData.new()
	rogue.character_name = "Rogue"
	rogue.description = "Fast and nimble"
	rogue.base_speed = 200.0
	rogue.max_health = 4
	rogue.attack_power = 1
	rogue.has_dash = true
	return rogue

static func create_mage() -> CharacterData:
	var mage = CharacterData.new()
	mage.character_name = "Mage"
	mage.description = "Magical ranged attacker"
	mage.base_speed = 130.0
	mage.max_health = 4
	mage.attack_power = 2
	mage.has_bow = true  # Represents ranged magic
	return mage

static func create_warrior() -> CharacterData:
	var warrior = CharacterData.new()
	warrior.character_name = "Warrior"
	warrior.description = "Balanced melee fighter"
	warrior.base_speed = 140.0
	warrior.max_health = 7
	warrior.attack_power = 2
	warrior.has_shield = true
	return warrior
