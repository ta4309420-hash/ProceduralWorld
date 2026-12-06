import noise
import random
from PIL import Image

# Настройки
WIDTH, HEIGHT = 800, 600
TILE_SIZE = 10

COLORS = {
    'water': (30, 144, 255),
    'sand': (238, 214, 175),
    'grass': (34, 139, 34),
    'forest': (0, 100, 0),
    'mountain': (105, 105, 105)
}

def generate_map(seed):
    img = Image.new('RGB', (WIDTH, HEIGHT))
    pixels = img.load()
    
    for y in range(HEIGHT):
        for x in range(WIDTH):
            nx = x / WIDTH - 0.5
            ny = y / HEIGHT - 0.5
            elevation = noise.pnoise2(nx * 3 + seed, ny * 3 + seed, octaves=4)
            
            if elevation < -0.1:
                color = COLORS['water']
            elif elevation < 0.0:
                color = COLORS['sand']
            elif elevation < 0.2:
                color = COLORS['grass']
            elif elevation < 0.4:
                color = COLORS['forest']
            else:
                color = COLORS['mountain']
                
            pixels[x, y] = color
            
    img.save("world.png")
    print(f"Карта сгенерирована! Seed: {seed}")

if __name__ == "__main__":
    seed = random.randint(0, 1000)
    generate_map(seed)
