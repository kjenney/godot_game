@tool
extends EditorScript

# Run this script from Godot Editor: File → Run
# It creates simple placeholder sprite textures for testing

func _run():
	print("=== Creating Placeholder Sprites ===")
	
	# Create folders if they don't exist
	var dir = DirAccess.open("res://")
	if not dir.dir_exists("assets"):
		dir.make_dir("assets")
	if not dir.dir_exists("assets/sprites"):
		dir.make_dir("assets/sprites")
	
	# Character colors
	var characters = {
		"warrior": Color.ROYAL_BLUE,
		"rogue": Color.GREEN,
		"mage": Color.PURPLE
	}
	
	# Create a simple square sprite for each character
	for char_name in characters:
		var color = characters[char_name]
		create_colored_sprite(char_name, color)
	
	print("=== Done! Check assets/sprites/ folder ===")
	print("Refresh the FileSystem (F5) to see new files")

func create_colored_sprite(char_name: String, color: Color):
	# Create a 32x32 image
	var img = Image.create(32, 32, false, Image.FORMAT_RGBA8)
	
	# Fill with color
	for x in range(32):
		for y in range(32):
			img.set_pixel(x, y, color)
	
	# Add a simple border to make it visible
	for x in range(32):
		img.set_pixel(x, 0, Color.WHITE)
		img.set_pixel(x, 31, Color.WHITE)
	for y in range(32):
		img.set_pixel(0, y, Color.WHITE)
		img.set_pixel(31, y, Color.WHITE)
	
	# Save as PNG
	var path = "res://assets/sprites/" + char_name + "_placeholder.png"
	img.save_png(path)
	print("Created: ", path)

# Alternative: Create using Godot's built-in shapes
func create_sprite_with_shapes(char_name: String, color: Color):
	# This would require creating actual scene files
	# For now, the simple colored squares work better
	pass
