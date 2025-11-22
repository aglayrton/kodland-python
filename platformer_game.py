import math
import random
from pygame import Rect

WIDTH = 800
HEIGHT = 600
TITLE = "Platform Adventure"

MENU = "menu"
PLAYING = "playing"
GAME_OVER = "game_over"
INSTRUCTIONS = "instructions"
VICTORY = "victory"

game_state = MENU
sound_enabled = True
coin_message_timer = 0


class AnimatedSprite:
    def __init__(self, x, y, idle_frames, walking_frames):
        self.x = x
        self.y = y
        self.idle_frames = idle_frames
        self.walking_frames = walking_frames
        self.current_frame = 0
        self.animation_counter = 0
        self.animation_speed = 10
        self.is_walking = False
        self.facing_right = True

    def update_animation(self):
        self.animation_counter += 1
        if self.animation_counter >= self.animation_speed:
            self.animation_counter = 0
            frames = self.walking_frames if self.is_walking else self.idle_frames
            self.current_frame = (self.current_frame + 1) % len(frames)

    def get_current_actor(self):
        frames = self.walking_frames if self.is_walking else self.idle_frames
        if self.current_frame >= len(frames):
            self.current_frame = 0
        return frames[self.current_frame]


class Player(AnimatedSprite):
    def __init__(self, x, y):
        idle = [Actor('hero_idle')]
        walking = [Actor('hero_walk1'), Actor('hero_walk2')]
        super().__init__(x, y, idle, walking)

        self.width = 32
        self.height = 48
        self.velocity_x = 0
        self.velocity_y = 0
        self.speed = 3
        self.jump_force = 12
        self.gravity = 0.6
        self.on_ground = False
        self.lives = 3
        self.coins = 0

    def move(self, direction):
        self.velocity_x = direction * self.speed
        self.is_walking = abs(direction) > 0
        if direction != 0:
            self.facing_right = direction > 0

    def jump(self):
        if self.on_ground:
            self.velocity_y = -self.jump_force
            sounds.jump.play()

    def update(self, platforms):
        self.velocity_y += self.gravity
        self.x += self.velocity_x
        self.y += self.velocity_y

        self.on_ground = False
        player_rect = Rect(self.x, self.y, self.width, self.height)

        for platform in platforms:
            if player_rect.colliderect(platform):
                if self.velocity_y > 0:
                    self.y = platform.top - self.height
                    self.velocity_y = 0
                    self.on_ground = True
                elif self.velocity_y < 0:
                    self.y = platform.bottom
                    self.velocity_y = 0

        self.x = max(0, min(WIDTH - self.width, self.x))

        if self.y > HEIGHT:
            self.lives -= 1
            self.x = 100
            self.y = 100
            self.velocity_y = 0

        self.update_animation()

    def get_rect(self):
        return Rect(self.x, self.y, self.width, self.height)

    def draw(self):
        actor = self.get_current_actor()
        actor.pos = (self.x + self.width/2, self.y + self.height/2)
        actor.flip_x = not self.facing_right
        actor.draw()


class Enemy(AnimatedSprite):
    def __init__(self, x, y, patrol_start, patrol_end):
        idle = [Actor('enemy_idle')]
        walking = [Actor('enemy_walk1'), Actor('enemy_walk2')]
        super().__init__(x, y, idle, walking)

        self.width = 32
        self.height = 32
        self.patrol_start = patrol_start
        self.patrol_end = patrol_end
        self.speed = 1.5
        self.direction = 1
        self.is_walking = True

    def update(self):
        self.x += self.speed * self.direction

        if self.x >= self.patrol_end:
            self.direction = -1
            self.facing_right = False
        elif self.x <= self.patrol_start:
            self.direction = 1
            self.facing_right = True

        self.update_animation()

    def get_rect(self):
        return Rect(self.x, self.y, self.width, self.height)

    def draw(self):
        actor = self.get_current_actor()
        actor.pos = (self.x + self.width/2, self.y + self.height/2)
        actor.flip_x = not self.facing_right
        actor.draw()


class Coin:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.width = 20
        self.height = 20
        self.collected = False
        self.animation = 0
        self.frame = 0
        self.frame_counter = 0
        self.actors = [Actor('coin1'), Actor('coin2'), Actor('coin3')]

    def update(self):
        self.animation = (self.animation + 0.1) % (2 * math.pi)
        self.frame_counter += 1
        if self.frame_counter >= 15:
            self.frame_counter = 0
            self.frame = (self.frame + 1) % len(self.actors)

    def get_rect(self):
        return Rect(self.x, self.y, self.width, self.height)

    def draw(self):
        if not self.collected:
            vertical_offset = math.sin(self.animation) * 3
            actor = self.actors[self.frame]
            actor.pos = (self.x + self.width/2, self.y + self.height/2 + vertical_offset)
            actor.draw()


class Button:
    def __init__(self, x, y, width, height, text):
        self.rect = Rect(x, y, width, height)
        self.text = text
        self.is_hovered = False

    def check_hover(self, mouse_pos):
        self.is_hovered = self.rect.collidepoint(mouse_pos)

    def is_clicked(self, mouse_pos):
        return self.rect.collidepoint(mouse_pos)


player = Player(100, 100)

platforms = [
    Rect(0, 550, 800, 50),
    Rect(200, 450, 150, 20),
    Rect(450, 350, 150, 20),
    Rect(100, 250, 150, 20),
    Rect(600, 450, 150, 20),
]

enemies = [
    Enemy(220, 418, 200, 330),
    Enemy(470, 318, 450, 580),
]

coins = [
    Coin(230, 400),
    Coin(280, 400),
    Coin(500, 300),
    Coin(150, 200),
    Coin(650, 400),
]

start_button = Button(300, 180, 200, 50, "Start Game")
instructions_button = Button(300, 250, 200, 50, "Instructions")
sound_button = Button(300, 320, 200, 50, "Sound: ON")
quit_button = Button(300, 390, 200, 50, "Quit")
menu_buttons = [start_button, instructions_button, sound_button, quit_button]


def update():
    global game_state, coin_message_timer

    if game_state == PLAYING:
        coin_message_timer = max(0, coin_message_timer - 1)

        direction = 0
        if keyboard.left:
            direction = -1
        elif keyboard.right:
            direction = 1
        player.move(direction)

        if keyboard.space:
            player.jump()

        player.update(platforms)

        for enemy in enemies:
            enemy.update()
            if player.get_rect().colliderect(enemy.get_rect()):
                player.lives -= 1
                player.x = 100
                player.y = 100
                sounds.damage.play()

        for coin in coins:
            if not coin.collected:
                coin.update()
                if player.get_rect().colliderect(coin.get_rect()):
                    coin.collected = True
                    player.coins += 1
                    coin_message_timer = 60
                    sounds.coin.play()

                    if player.coins >= len(coins):
                        game_state = VICTORY
                        sounds.victory.play()

        if player.lives <= 0:
            game_state = GAME_OVER


def draw():
    screen.clear()

    if game_state == MENU:
        draw_menu()
    elif game_state == PLAYING:
        draw_game()
    elif game_state == GAME_OVER:
        draw_game_over()
    elif game_state == INSTRUCTIONS:
        draw_instructions()
    elif game_state == VICTORY:
        draw_victory()


def draw_menu():
    screen.fill((50, 100, 150))
    screen.draw.text("PLATFORM ADVENTURE", center=(WIDTH/2, 100),
                     fontsize=50, color="white")

    for button in menu_buttons:
        color = (100, 200, 100) if button.is_hovered else (70, 140, 70)
        screen.draw.filled_rect(button.rect, color)
        screen.draw.text(button.text, center=button.rect.center,
                        fontsize=30, color="white")


def draw_game():
    screen.fill((135, 206, 235))

    for platform in platforms:
        screen.draw.filled_rect(platform, (101, 67, 33))

    for coin in coins:
        coin.draw()

    player.draw()

    for enemy in enemies:
        enemy.draw()

    screen.draw.text(f"Lives: {player.lives}", topleft=(10, 10),
                    fontsize=30, color="white")
    screen.draw.text(f"Coins: {player.coins}/{len(coins)}", topleft=(10, 40),
                    fontsize=30, color="white")

    if coin_message_timer > 0:
        screen.draw.text("COIN COLLECTED!", center=(WIDTH/2, 150),
                        fontsize=40, color=(255, 215, 0))


def draw_game_over():
    screen.fill((50, 50, 50))
    screen.draw.text("GAME OVER", center=(WIDTH/2, HEIGHT/2 - 50),
                    fontsize=60, color="red")
    screen.draw.text(f"Coins Collected: {player.coins}/{len(coins)}",
                    center=(WIDTH/2, HEIGHT/2 + 20), fontsize=40, color="white")
    screen.draw.text("Press ESC to return to menu",
                    center=(WIDTH/2, HEIGHT/2 + 80), fontsize=30, color="white")


def draw_instructions():
    screen.fill((40, 40, 80))
    screen.draw.text("INSTRUCTIONS", center=(WIDTH/2, 80),
                    fontsize=50, color="white")

    screen.draw.text("CONTROLS:", topleft=(150, 150),
                    fontsize=35, color=(100, 200, 255))
    screen.draw.text("← → Arrows - Move left/right", topleft=(150, 200),
                    fontsize=25, color="white")
    screen.draw.text("SPACE - Jump", topleft=(150, 240),
                    fontsize=25, color="white")
    screen.draw.text("ESC - Return to menu (at game end)", topleft=(150, 280),
                    fontsize=25, color="white")

    screen.draw.text("OBJECTIVE:", topleft=(150, 350),
                    fontsize=35, color=(255, 215, 0))
    screen.draw.text("• Collect all 5 golden coins", topleft=(150, 400),
                    fontsize=25, color="white")
    screen.draw.text("• Avoid red enemies (they take lives)", topleft=(150, 440),
                    fontsize=25, color="white")
    screen.draw.text("• Don't fall from platforms (lose 1 life)", topleft=(150, 480),
                    fontsize=25, color="white")
    screen.draw.text("• You have 3 lives total", topleft=(150, 520),
                    fontsize=25, color="white")

    screen.draw.text("Press ESC to return to menu",
                    center=(WIDTH/2, 570), fontsize=25, color=(150, 150, 150))


def draw_victory():
    screen.fill((20, 80, 20))
    pulse = abs(math.sin(random.uniform(0, 2 * math.pi))) * 20
    screen.draw.text("CONGRATULATIONS!", center=(WIDTH/2, HEIGHT/2 - 80),
                    fontsize=70 + int(pulse), color=(255, 215, 0))
    screen.draw.text("You collected all coins!", center=(WIDTH/2, HEIGHT/2),
                    fontsize=40, color="white")
    screen.draw.text(f"Total Coins: {len(coins)}/{len(coins)}",
                    center=(WIDTH/2, HEIGHT/2 + 60), fontsize=35, color=(255, 215, 0))
    screen.draw.text("Press ESC to return to menu",
                    center=(WIDTH/2, HEIGHT/2 + 120), fontsize=28, color=(150, 255, 150))


def on_mouse_move(pos):
    if game_state == MENU:
        for button in menu_buttons:
            button.check_hover(pos)


def on_mouse_down(pos):
    global game_state, sound_enabled, player, coins, coin_message_timer

    if game_state == MENU:
        if start_button.is_clicked(pos):
            game_state = PLAYING
            player = Player(100, 100)
            coins = [
                Coin(230, 400),
                Coin(280, 400),
                Coin(500, 300),
                Coin(150, 200),
                Coin(650, 400),
            ]
            sounds.click.play()

        elif instructions_button.is_clicked(pos):
            game_state = INSTRUCTIONS
            sounds.click.play()

        elif sound_button.is_clicked(pos):
            sound_enabled = not sound_enabled
            sound_button.text = f"Sound: {'ON' if sound_enabled else 'OFF'}"
            sounds.click.play()

        elif quit_button.is_clicked(pos):
            exit()


def on_key_down(key):
    global game_state

    if (game_state == GAME_OVER or
        game_state == INSTRUCTIONS or
        game_state == VICTORY) and key == keys.ESCAPE:
        game_state = MENU