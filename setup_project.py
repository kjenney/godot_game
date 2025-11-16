#!/usr/bin/env python3
"""
Godot 4 Project Setup Automation Script

This script automates the setup steps described in QUICK_START.md:
1. Creates project structure (folders)
2. Generates project.godot configuration file
3. Creates scene files (player.tscn, game_world.tscn)
4. Creates default_characters.gd helper script
5. Sets up GameManager autoload
6. Configures the main scene
"""

import os
import sys
from pathlib import Path


class GodotProjectSetup:
    def __init__(self, project_root=None):
        """Initialize the setup with project root directory."""
        self.project_root = Path(project_root or os.getcwd())
        self.scenes_dir = self.project_root / "scenes"
        self.scripts_dir = self.project_root / "scripts"
        self.characters_dir = self.project_root / "characters"

    def create_folder_structure(self):
        """Create necessary project folders."""
        print("📁 Creating folder structure...")

        folders = [
            self.scenes_dir,
            self.scripts_dir,
            self.characters_dir,
        ]

        for folder in folders:
            folder.mkdir(parents=True, exist_ok=True)
            print(f"   ✓ {folder.relative_to(self.project_root)}/")

        print("   Done!\n")

    def create_project_godot(self):
        """Create the project.godot configuration file."""
        print("⚙️  Creating project.godot...")

        project_godot_content = '''[application]

config/name="Zelda-style Game"
config/description="A top-down Zelda-style game with multiple characters"
run/main_scene="res://scenes/game_world.tscn"
config/features=PackedStringArray("4.3", "Forward Plus")
config/icon="res://icon.svg"

[autoload]

GameManager="*res://scripts/game_manager.gd"

[display]

window/size/viewport_width=1280
window/size/viewport_height=720
window/size/resizable=true
window/stretch/mode="canvas_items"

[input]

ui_left={
"deadzone": 0.5,
"events": [Object(InputEventKey,"resource_local_to_scene":false,"resource_name":"","device":0,"window_id":0,"alt_pressed":false,"shift_pressed":false,"ctrl_pressed":false,"meta_pressed":false,"pressed":false,"keycode":4194319,"physical_keycode":0,"key_label":0,"unicode":0,"location":0,"echo":false,"script":null)
, Object(InputEventJoypadButton,"resource_local_to_scene":false,"resource_name":"","device":0,"button_index":13,"pressure":0.0,"pressed":false,"script":null)
, Object(InputEventKey,"resource_local_to_scene":false,"resource_name":"","device":0,"window_id":0,"alt_pressed":false,"shift_pressed":false,"ctrl_pressed":false,"meta_pressed":false,"pressed":false,"keycode":0,"physical_keycode":65,"key_label":0,"unicode":0,"location":0,"echo":false,"script":null)
]
}
ui_right={
"deadzone": 0.5,
"events": [Object(InputEventKey,"resource_local_to_scene":false,"resource_name":"","device":0,"window_id":0,"alt_pressed":false,"shift_pressed":false,"ctrl_pressed":false,"meta_pressed":false,"pressed":false,"keycode":4194321,"physical_keycode":0,"key_label":0,"unicode":0,"location":0,"echo":false,"script":null)
, Object(InputEventJoypadButton,"resource_local_to_scene":false,"resource_name":"","device":0,"button_index":14,"pressure":0.0,"pressed":false,"script":null)
, Object(InputEventKey,"resource_local_to_scene":false,"resource_name":"","device":0,"window_id":0,"alt_pressed":false,"shift_pressed":false,"ctrl_pressed":false,"meta_pressed":false,"pressed":false,"keycode":0,"physical_keycode":68,"key_label":0,"unicode":0,"location":0,"echo":false,"script":null)
]
}
ui_up={
"deadzone": 0.5,
"events": [Object(InputEventKey,"resource_local_to_scene":false,"resource_name":"","device":0,"window_id":0,"alt_pressed":false,"shift_pressed":false,"ctrl_pressed":false,"meta_pressed":false,"pressed":false,"keycode":4194320,"physical_keycode":0,"key_label":0,"unicode":0,"location":0,"echo":false,"script":null)
, Object(InputEventJoypadButton,"resource_local_to_scene":false,"resource_name":"","device":0,"button_index":11,"pressure":0.0,"pressed":false,"script":null)
, Object(InputEventKey,"resource_local_to_scene":false,"resource_name":"","device":0,"window_id":0,"alt_pressed":false,"shift_pressed":false,"ctrl_pressed":false,"meta_pressed":false,"pressed":false,"keycode":0,"physical_keycode":87,"key_label":0,"unicode":0,"location":0,"echo":false,"script":null)
]
}
ui_down={
"deadzone": 0.5,
"events": [Object(InputEventKey,"resource_local_to_scene":false,"resource_name":"","device":0,"window_id":0,"alt_pressed":false,"shift_pressed":false,"ctrl_pressed":false,"meta_pressed":false,"pressed":false,"keycode":4194322,"physical_keycode":0,"key_label":0,"unicode":0,"location":0,"echo":false,"script":null)
, Object(InputEventJoypadButton,"resource_local_to_scene":false,"resource_name":"","device":0,"button_index":12,"pressure":0.0,"pressed":false,"script":null)
, Object(InputEventKey,"resource_local_to_scene":false,"resource_name":"","device":0,"window_id":0,"alt_pressed":false,"shift_pressed":false,"ctrl_pressed":false,"meta_pressed":false,"pressed":false,"keycode":0,"physical_keycode":83,"key_label":0,"unicode":0,"location":0,"echo":false,"script":null)
]
}

[rendering]

textures/canvas_textures/default_texture_filter=0
'''

        project_file = self.project_root / "project.godot"
        project_file.write_text(project_godot_content)
        print(f"   ✓ Created {project_file.name}")
        print("   ✓ Configured GameManager autoload")
        print("   ✓ Set main scene to game_world.tscn")
        print("   ✓ Configured WASD + Arrow keys input\n")

    def create_default_characters_script(self):
        """Create the default_characters.gd helper script."""
        print("👥 Creating default_characters.gd...")

        default_characters_content = '''extends Node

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
'''

        script_file = self.scripts_dir / "default_characters.gd"
        script_file.write_text(default_characters_content)
        print(f"   ✓ Created {script_file.relative_to(self.project_root)}\n")

    def create_player_scene(self):
        """Create the player.tscn scene file."""
        print("🎮 Creating player.tscn...")

        # Godot .tscn format for Player scene with CharacterBody2D, AnimatedSprite2D, and CollisionShape2D
        player_scene_content = '''[gd_scene load_steps=3 format=3 uid="uid://b5qxwv8ywqy8c"]

[ext_resource type="Script" path="res://scripts/player.gd" id="1_player"]

[sub_resource type="CapsuleShape2D" id="CapsuleShape2D_player"]
radius = 8.0
height = 24.0

[node name="Player" type="CharacterBody2D"]
script = ExtResource("1_player")

[node name="AnimatedSprite2D" type="AnimatedSprite2D" parent="."]

[node name="CollisionShape2D" type="CollisionShape2D" parent="."]
shape = SubResource("CapsuleShape2D_player")
'''

        scene_file = self.scenes_dir / "player.tscn"
        scene_file.write_text(player_scene_content)
        print(f"   ✓ Created {scene_file.relative_to(self.project_root)}")
        print("   ✓ Added CharacterBody2D node")
        print("   ✓ Added AnimatedSprite2D node")
        print("   ✓ Added CollisionShape2D with CapsuleShape2D")
        print("   ✓ Attached player.gd script\n")

    def create_game_world_scene(self):
        """Create the game_world.tscn scene file."""
        print("🌍 Creating game_world.tscn...")

        # Godot .tscn format for GameWorld scene
        game_world_scene_content = '''[gd_scene load_steps=4 format=3 uid="uid://cmhj2vb4nxr7q"]

[ext_resource type="Script" path="res://scripts/game_world.gd" id="1_gameworld"]
[ext_resource type="PackedScene" uid="uid://b5qxwv8ywqy8c" path="res://scenes/player.tscn" id="2_player"]
[ext_resource type="Script" path="res://scripts/camera_follow.gd" id="3_camera"]

[node name="GameWorld" type="Node2D"]
script = ExtResource("1_gameworld")
player_scene = ExtResource("2_player")

[node name="ColorRect" type="ColorRect" parent="."]
offset_left = -1000.0
offset_top = -1000.0
offset_right = 1000.0
offset_bottom = 1000.0
color = Color(0.2, 0.4, 0.2, 1)

[node name="PlayerSpawnPoint" type="Marker2D" parent="."]
position = Vector2(500, 300)

[node name="Camera2D" type="Camera2D" parent="."]
enabled = true
script = ExtResource("3_camera")
'''

        scene_file = self.scenes_dir / "game_world.tscn"
        scene_file.write_text(game_world_scene_content)
        print(f"   ✓ Created {scene_file.relative_to(self.project_root)}")
        print("   ✓ Added ColorRect background (green floor)")
        print("   ✓ Added PlayerSpawnPoint marker at (500, 300)")
        print("   ✓ Added Camera2D with camera_follow.gd script")
        print("   ✓ Attached game_world.gd script")
        print("   ✓ Linked player.tscn as player_scene export\n")

    def create_icon_placeholder(self):
        """Create a simple SVG icon placeholder if it doesn't exist."""
        icon_path = self.project_root / "icon.svg"

        if icon_path.exists():
            print("✓ icon.svg already exists\n")
            return

        print("🎨 Creating icon.svg placeholder...")

        # Simple SVG icon
        svg_content = '''<svg height="128" width="128" xmlns="http://www.w3.org/2000/svg">
  <rect width="128" height="128" fill="#478CBF"/>
  <circle cx="64" cy="64" r="40" fill="#FFFFFF"/>
  <circle cx="64" cy="64" r="30" fill="#478CBF"/>
</svg>
'''

        icon_path.write_text(svg_content)
        print(f"   ✓ Created {icon_path.name}\n")

    def create_test_world_script(self):
        """Create a modified game_world.gd for quick testing."""
        print("🧪 Creating test version of game_world.gd...")

        # Check if we should backup the original
        game_world_path = self.scripts_dir / "game_world.gd"
        backup_path = self.scripts_dir / "game_world.gd.backup"

        if game_world_path.exists() and not backup_path.exists():
            # Backup original
            backup_path.write_text(game_world_path.read_text())
            print(f"   ✓ Backed up original to game_world.gd.backup")

        # Create test version with auto-character selection
        test_version = '''extends Node2D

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
'''

        game_world_path.write_text(test_version)
        print(f"   ✓ Updated game_world.gd with auto-test character")
        print("   ℹ️  This version auto-creates a test character for quick testing\n")

    def print_next_steps(self):
        """Print instructions for what to do next."""
        print("=" * 60)
        print("✅ PROJECT SETUP COMPLETE!")
        print("=" * 60)
        print()
        print("📋 What was created:")
        print("   • project.godot - Main project configuration")
        print("   • scenes/player.tscn - Player scene with CharacterBody2D")
        print("   • scenes/game_world.tscn - Game world with spawn point")
        print("   • scripts/default_characters.gd - Helper for test characters")
        print("   • icon.svg - Placeholder project icon")
        print()
        print("🎮 NEXT STEPS:")
        print()
        print("1. Open the project in Godot 4:")
        print("   • Launch Godot 4")
        print("   • Click 'Import'")
        print(f"   • Navigate to: {self.project_root}")
        print("   • Select 'project.godot'")
        print()
        print("2. Setup Player Animations:")
        print("   • Open scenes/player.tscn")
        print("   • Select AnimatedSprite2D node")
        print("   • In Inspector: SpriteFrames > New SpriteFrames")
        print("   • Click the SpriteFrames resource to open the editor")
        print("   • Add icon.svg as frames for 'default' animation")
        print("   • (Or create: idle_down, walk_down, walk_up, walk_left, walk_right)")
        print()
        print("3. Test the game:")
        print("   • Press F5 to run the project")
        print("   • Use WASD or Arrow Keys to move")
        print("   • The camera should follow the player")
        print()
        print("4. Optional - Use default characters:")
        print("   In any script, you can use:")
        print("   var hero = DefaultCharacters.create_hero()")
        print("   GameManager.set_character(hero)")
        print()
        print("📚 For more information, see:")
        print("   • QUICK_START.md - Quick setup guide")
        print("   • SETUP_GUIDE.md - Detailed setup instructions")
        print("   • README.md - Project overview")
        print()
        print("=" * 60)

    def run_setup(self):
        """Run the complete setup process."""
        print("🚀 Starting Godot 4 Project Setup")
        print("=" * 60)
        print(f"Project root: {self.project_root}")
        print()

        try:
            self.create_folder_structure()
            self.create_project_godot()
            self.create_default_characters_script()
            self.create_icon_placeholder()
            self.create_player_scene()
            self.create_game_world_scene()
            self.create_test_world_script()
            self.print_next_steps()

            return True

        except Exception as e:
            print(f"❌ Error during setup: {e}")
            import traceback
            traceback.print_exc()
            return False


def main():
    """Main entry point."""
    # Determine project root
    if len(sys.argv) > 1:
        project_root = sys.argv[1]
    else:
        project_root = os.getcwd()

    # Run setup
    setup = GodotProjectSetup(project_root)
    success = setup.run_setup()

    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
