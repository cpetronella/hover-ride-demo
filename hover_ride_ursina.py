from ursina import *

class HoverRide(Entity):
    def __init__(self, **kwargs):
        super().__init__()
        self.model = 'cube'
        self.color = color.azure
        self.scale = (1, 0.2, 2)
        self.collider = 'box'
        self.position = (0, 1, 0)
        self.speed = 5
        for key, value in kwargs.items():
            setattr(self, key, value)

    def update(self):
        # Constant forward movement
        self.z -= time.dt * self.speed

        # Steering left/right
        if held_keys['a']:
            self.x -= time.dt * self.speed
        if held_keys['d']:
            self.x += time.dt * self.speed

        # Keep the hovercraft within bounds
        self.x = clamp(self.x, -10, 10)

class Boost(Entity):
    def __init__(self, position=(0,0,0)):
        super().__init__()
        self.model = 'sphere'
        self.color = color.green
        self.scale = 0.5
        self.position = position
        self.collider = 'sphere'

    def apply_to(self, player):
        # Double the player's speed briefly
        player.speed *= 2
        destroy(self)

def update():
    # Check for collisions between the player and boosts
    for b in boosts:
        if player.intersects(b).hit:
            b.apply_to(player)

app = Ursina()
window.title = '3D Hover Ride Starter'

# Ground plane for visual reference
ground = Entity(model='plane', scale=(20, 1, 50), color=color.dark_gray, collider='box')

# Player hovercraft
player = HoverRide()

# Create some boost orbs ahead on the track
boosts = []
for i in range(5):
    b = Boost(position=(random.uniform(-9, 9), 1, random.uniform(-20, -5)))
    boosts.append(b)

app.run()
