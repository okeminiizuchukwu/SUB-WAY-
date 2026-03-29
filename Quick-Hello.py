import pygame

# --- Game Initialization ---
pygame.init()

# --- Screen Dimensions ---
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Xoft Runner") # Your game's title!

# --- Colors ---
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (0, 0, 255)

# --- Player Properties ---
player_width = 50
player_height = 80
player_x = SCREEN_WIDTH // 2 - player_width // 2 # Start in the middle
player_y = SCREEN_HEIGHT - player_height - 30 # A bit above the bottom
player_speed = 5 # How fast the player moves horizontally

# --- Game Loop ---
running = True
clock = pygame.time.Clock() # To control game speed

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # --- Player Movement (Input Handling) ---
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player_x -= player_speed
    if keys[pygame.K_RIGHT]:
        player_x += player_speed

    # Keep player within screen bounds
    if player_x < 0:
        player_x = 0
    if player_x > SCREEN_WIDTH - player_width:
        player_x = SCREEN_WIDTH - player_width

    # --- Drawing ---
    screen.fill(BLACK) # Clear the screen each frame
    pygame.draw.rect(screen, BLUE, (player_x, player_y, player_width, player_height)) # Draw our player

    # --- Update Display ---
    pygame.display.flip()

    # --- Frame Rate Control ---
    clock.tick(60) # Limit to 60 frames per second

# --- Quit Game ---
pygame.quit()