from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController
from perlin_noise import PerlinNoise
import random

app = Ursina()

# Window settings
window.title = 'Minecraft Clone - Python'
window.borderless = False
window.fullscreen = False
window.exit_button.visible = False
window.fps_counter.enabled = True

# Noise for terrain generation
noise = PerlinNoise(octaves=3, seed=random.randint(1, 1000))

# Block textures
grass_texture = load_texture('assets/grass_block.png')  # optional - illana default color use aagum
stone_texture = load_texture('assets/stone_block.png')
dirt_texture  = load_texture('assets/dirt_block.png')
brick_texture = load_texture('assets/brick_block.png')

# Default colors (texture illana ithu use aagum)
block_colors = {
    'grass': color.lime,
    'dirt':  color.brown,
    'stone': color.gray,
    'brick': color.red
}

class Voxel(Button):
    def __init__(self, position=(0,0,0), block_type='grass'):
        super().__init__(
            parent=scene,
            position=position,
            model='cube',
            origin_y=0.5,
            texture='white_cube',
            color=block_colors.get(block_type, color.white),
            highlight_color=color.lime,
            scale=1
        )
        self.block_type = block_type

    def input(self, key):
        if self.hovered:
            if key == 'left mouse down':
                # Break block
                destroy(self)
            if key == 'right mouse down':
                # Place new block
                Voxel(position=self.position + mouse.normal, block_type=player.selected_block)

# Generate terrain
def generate_terrain(size=20, height_scale=8):
    for z in range(size):
        for x in range(size):
            y = int(noise([x/15, z/15]) * height_scale)
            # Grass on top
            Voxel(position=(x, y, z), block_type='grass')
            # Dirt below
            for dy in range(1, 4):
                if y - dy >= 0:
                    Voxel(position=(x, y-dy, z), block_type='dirt')
            # Stone further below
            for dy in range(4, 8):
                if y - dy >= 0:
                    Voxel(position=(x, y-dy, z), block_type='stone')

# Sky & lighting
Sky(color=color.cyan)
AmbientLight(color=color.rgba(100, 100, 100, 0.1))
DirectionalLight(direction=(1,1,1), color=color.white)

# Generate world
generate_terrain(size=25)

# Player
player = FirstPersonController()
player.gravity = 0.5
player.jump_height = 2
player.speed = 6
player.selected_block = 'grass'   # default block to place

# Block selection UI
def input(key):
    if key == '1':
        player.selected_block = 'grass'
        print("Selected: Grass")
    if key == '2':
        player.selected_block = 'dirt'
        print("Selected: Dirt")
    if key == '3':
        player.selected_block = 'stone'
        print("Selected: Stone")
    if key == '4':
        player.selected_block = 'brick'
        print("Selected: Brick")

# Instructions
Text(
    text="WASD - Move | Space - Jump | Left Click - Break | Right Click - Place\n1=Grass  2=Dirt  3=Stone  4=Brick",
    position=(-0.85, 0.45),
    scale=1.2,
    background=True
)

app.run()
