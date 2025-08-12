"""
Nhóm 2: Chủ đề: Game bắn thiên thạch cơ bảnbản
Nguyễn Minh Khang   24-0-00348
Nguyễn Hán Việt     24-0-30149
Đặng Minh Đức       24-0-00229
"""
from __future__ import division
import pygame
import random
from os import path
import json

## thư mục tài nguyên
img_dir = path.join(path.dirname(__file__), 'assets')
sound_folder = path.join(path.dirname(__file__), 'sounds')

###############################
## sẽ được đặt trong "constant.py" sau này
WIDTH = 480
HEIGHT = 600
FPS = 60
POWERUP_TIME = 5000
BAR_LENGTH = 100
BAR_HEIGHT = 10

# Định nghĩa màu sắc 
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
###############################

###############################
## sẽ được đặt trong "__init__.py" sau này
## khởi tạo pygame và tạo cửa sổ
pygame.init()
pygame.mixer.init()  ## Dành cho âm thanh
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Bắn Tàu Vũ Trụ")
clock = pygame.time.Clock()     ## Để đồng bộ FPS
###############################

font_name = pygame.font.match_font('Times New Roman')  ## Chọn phông chữ đa nền tảng

# Đường dẫn file lưu điểm số cao và cài đặt
HIGHSCORE_FILE = "highscore.json"
SETTINGS_FILE = "settings.json"

def load_highscores():
    try:
        with open(HIGHSCORE_FILE, 'r') as file:
            data = json.load(file)
            return sorted(data.get("scores", []), key=lambda x: x["score"], reverse=True)[:10]
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def save_highscore(name, score):
    scores = load_highscores()
    scores.append({"name": name, "score": score})
    scores = sorted(scores, key=lambda x: x["score"], reverse=True)[:10]
    with open(HIGHSCORE_FILE, 'w') as file:
        json.dump({"scores": scores}, file)
    return scores[0]["name"], scores[0]["score"] if scores else ("", 0)

def load_settings():
    try:
        with open(SETTINGS_FILE, 'r') as file:
            data = json.load(file)
            return data.get("volume", 0.2), data.get("difficulty", "Normal")
    except (FileNotFoundError, json.JSONDecodeError):
        return 0.2, "Normal"

def save_settings(volume, difficulty):
    with open(SETTINGS_FILE, 'w') as file:
        json.dump({"volume": volume, "difficulty": difficulty}, file)

def get_difficulty_params(diff):
    if diff == "Easy":
        return 3, 8, 1.5  # tốc độ mob min/max, thời gian sinh mob
    elif diff == "Hard":
        return 7, 25, 0.8
    elif diff == "Dangerous":
        return 10, 30, 0.5
    else:  # Normal
        return 5, 20, 1.0

def input_player_name():
    player_name = ""
    input_active = True
    input_rect = pygame.Rect(WIDTH/2 - 100, HEIGHT/2 + 20, 200, 40)
    
    while input_active:
        # Use the background image instead of filling with black
        screen.blit(background, background_rect)
        draw_text(screen, "Nhập tên của bạn:", 30, WIDTH/2, HEIGHT/2 - 20)
        pygame.draw.rect(screen, WHITE, input_rect, 2)
        text_surface = pygame.font.Font(font_name, 30).render(player_name, True, WHITE)
        screen.blit(text_surface, (input_rect.x + 5, input_rect.y + 5))
        draw_text(screen, "Nhấn [ENTER] để xác nhận", 20, WIDTH/2, HEIGHT/2 + 70)
        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN and player_name:
                    input_active = False
                elif event.key == pygame.K_BACKSPACE:
                    player_name = player_name[:-1]
                elif event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    quit()
                elif len(player_name) < 10:  # Giới hạn độ dài tên
                    player_name += event.unicode if event.unicode.isalnum() else ""

    return player_name if player_name else "Người chơi"

def confirm_name(player_name):
    confirm_active = True
    while confirm_active:
        screen.blit(background, background_rect)
        draw_text(screen, f"Tên: {player_name}", 30, WIDTH/2, HEIGHT/2 - 20)
        draw_text(screen, "Nhấn [ENTER] để bắt đầu trò chơi", 20, WIDTH/2, HEIGHT/2 + 20)
        draw_text(screen, "Nhấn [BACKSPACE] để sửa tên", 20, WIDTH/2, HEIGHT/2 + 50)
        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    confirm_active = False
                elif event.key == pygame.K_BACKSPACE:
                    return False
                elif event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    quit()
    return True

def settings_menu():
    volume, difficulty = load_settings()
    pygame.mixer.music.set_volume(volume)
    setting_active = True
    difficulties = ["Easy", "Normal", "Hard", "Dangerous"]
    difficulty_index = difficulties.index(difficulty)
    
    # Save the current screen state
    screen_copy = screen.copy()
    
    while setting_active:
        # Blit the background image
        screen.blit(background, background_rect)
        draw_text(screen, "Cài Đặt", 30, WIDTH/2, HEIGHT/2 - 100)
        draw_text(screen, f"Âm lượng: {int(volume * 100)}%", 20, WIDTH/2, HEIGHT/2 - 50)
        draw_text(screen, "[LEFT]/[RIGHT] để điều chỉnh âm lượng", 15, WIDTH/2, HEIGHT/2 - 20)
        draw_text(screen, f"Độ khó: {difficulties[difficulty_index]}", 20, WIDTH/2, HEIGHT/2 + 10)
        draw_text(screen, "[UP]/[DOWN] để thay đổi độ khó", 15, WIDTH/2, HEIGHT/2 + 40)
        draw_text(screen, "Nhấn [ENTER] để lưu và thoát", 20, WIDTH/2, HEIGHT/2 + 80)
        draw_text(screen, "Nhấn [ESC] để thoát không lưu", 20, WIDTH/2, HEIGHT/2 + 110)
        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    save_settings(volume, difficulties[difficulty_index])
                    setting_active = False
                elif event.key == pygame.K_ESCAPE:
                    setting_active = False
                elif event.key == pygame.K_LEFT:
                    volume = max(0.0, volume - 0.1)
                    pygame.mixer.music.set_volume(volume)
                elif event.key == pygame.K_RIGHT:
                    volume = min(1.0, volume + 0.1)
                    pygame.mixer.music.set_volume(volume)
                elif event.key == pygame.K_UP:
                    difficulty_index = (difficulty_index - 1) % len(difficulties)
                elif event.key == pygame.K_DOWN:
                    difficulty_index = (difficulty_index + 1) % len(difficulties)

    # Restore the saved screen state
    screen.blit(screen_copy, (0, 0))
    pygame.display.flip()

    return difficulties[difficulty_index]

def show_top_scores():
    # Save the current screen state
    screen_copy = screen.copy()
    scores = load_highscores()
    viewing = True
    while viewing:
        # Use the background image
        screen.blit(background, background_rect)
        draw_text(screen, "Top 10 Điểm Cao Nhất", 30, WIDTH/2, HEIGHT/2 - 200)
        for i, score in enumerate(scores):
            draw_text(screen, f"{i+1}. {score['name']} - {score['score']}", 20, WIDTH/2, HEIGHT/2 - 150 + i*30)
        draw_text(screen, "Nhấn [ENTER] để quay lại", 20, WIDTH/2, HEIGHT/2 + 160)
        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    viewing = False
                elif event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    quit()

    # Restore the saved screen state
    screen.blit(screen_copy, (0, 0))
    pygame.display.flip()

def show_game_over(score, highscore_name, highscore_value, player_name):
    screen.blit(background, background_rect)
    draw_text(screen, "TRÒ CHƠI KẾT THÚC!", 40, WIDTH/2, HEIGHT/2 - 100)
    draw_text(screen, f"Điểm của bạn: {score}", 30, WIDTH/2, HEIGHT/2 - 50)
    draw_text(screen, f"Kỷ lục: {highscore_name} - {highscore_value}", 30, WIDTH/2, HEIGHT/2)
    draw_text(screen, "Nhấn [ENTER] để quay lại menu", 20, WIDTH/2, HEIGHT/2 + 50)
    draw_text(screen, "Nhấn [R] để chơi lại", 20, WIDTH/2, HEIGHT/2 + 80)
    draw_text(screen, "Nhấn [T] để xem top 10 điểm", 20, WIDTH/2, HEIGHT/2 + 110)
    pygame.display.flip()

    waiting = True
    action = None
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    action = "menu"
                    waiting = False
                elif event.key == pygame.K_r:
                    action = "replay"
                    waiting = False
                elif event.key == pygame.K_t:
                    show_top_scores()
                elif event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    quit()
    return action, player_name

def main_menu():
    global screen
    menu_song = pygame.mixer.music.load(path.join(sound_folder, "menu.ogg"))
    volume, _ = load_settings()
    pygame.mixer.music.set_volume(volume)
    pygame.mixer.music.play(-1)

    title = pygame.image.load(path.join(img_dir, "main.png")).convert()
    title = pygame.transform.scale(title, (WIDTH, HEIGHT), screen)

    highscore_name, highscore_value = load_highscores()[0] if load_highscores() else ("", 0)

    screen.blit(title, (0,0))
    pygame.display.update()

    while True:
        screen.blit(title, (0, 0))
        draw_text(screen, "Nhấn [ENTER] để bắt đầu", 30, WIDTH/2, HEIGHT/2 - 20)
        draw_text(screen, "Nhấn [S] để cài đặt", 30, WIDTH/2, HEIGHT/2 + 20)
        draw_text(screen, "Nhấn [T] để xem điểm", 30, WIDTH/2, HEIGHT/2 + 60)
        draw_text(screen, "hoặc [Q] để thoát", 30, WIDTH/2, HEIGHT/2 + 100)
        pygame.display.flip()

        ev = pygame.event.poll()
        if ev.type == pygame.KEYDOWN:
            if ev.key == pygame.K_RETURN:
                break
            elif ev.key == pygame.K_s:
                settings_menu()
                volume, _ = load_settings()
                pygame.mixer.music.set_volume(volume)
                pygame.mixer.music.play(-1)
            elif ev.key == pygame.K_t:
                show_top_scores()
            elif ev.key == pygame.K_q:
                pygame.quit()
                quit()
        elif ev.type == pygame.QUIT:
            pygame.quit()
            quit()

    pygame.mixer.music.stop()
    while True:
        player_name = input_player_name()
        if confirm_name(player_name):
            break

    ready = pygame.mixer.Sound(path.join(sound_folder,'getready.ogg'))
    ready.play()
    screen.fill(BLACK)
    draw_text(screen, "SẴN SÀNG!", 40, WIDTH/2, HEIGHT/2)
    pygame.display.update()
    pygame.time.wait(1000)
    
    return player_name

def draw_text(surf, text, size, x, y):
    ## chọn phông chữ đa nền tảng để hiển thị điểm số
    font = pygame.font.Font(font_name, size)
    text_surface = font.render(text, True, WHITE)       ## True cho biết phông chữ được làm mịn
    text_rect = text_surface.get_rect()
    text_rect.midtop = (x, y)
    surf.blit(text_surface, text_rect)


def draw_shield_bar(surf, x, y, pct):
    pct = max(pct, 0) 
    fill = (pct / 100) * BAR_LENGTH
    outline_rect = pygame.Rect(x, y, BAR_LENGTH, BAR_HEIGHT)
    fill_rect = pygame.Rect(x, y, fill, BAR_HEIGHT)
    pygame.draw.rect(surf, GREEN, fill_rect)
    pygame.draw.rect(surf, WHITE, outline_rect, 2)


def draw_lives(surf, x, y, lives, img):
    for i in range(lives):
        img_rect= img.get_rect()
        img_rect.x = x + 30 * i
        img_rect.y = y
        surf.blit(img, img_rect)


def newmob():
    mob_element = Mob()
    all_sprites.add(mob_element)
    mobs.add(mob_element)

class Explosion(pygame.sprite.Sprite):
    def __init__(self, center, size):
        pygame.sprite.Sprite.__init__(self)
        self.size = size
        self.image = explosion_anim[self.size][0]
        self.rect = self.image.get_rect()
        self.rect.center = center
        self.frame = 0 
        self.last_update = pygame.time.get_ticks()
        self.frame_rate = 75

    def update(self):
        now = pygame.time.get_ticks()
        if now - self.last_update > self.frame_rate:
            self.last_update = now
            self.frame += 1
            if self.frame == len(explosion_anim[self.size]):
                self.kill()
            else:
                center = self.rect.center
                self.image = explosion_anim[self.size][self.frame]
                self.rect = self.image.get_rect()
                self.rect.center = center


class Player(pygame.sprite.Sprite):
    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        ## thu nhỏ hình ảnh người chơi
        self.image = pygame.transform.scale(player_img, (50, 38))
        self.image.set_colorkey(BLACK)
        self.rect = self.image.get_rect()
        self.radius = 20
        self.rect.centerx = WIDTH / 2
        self.rect.bottom = HEIGHT - 10
        self.speedx = 0 
        self.shield = 100
        self.shoot_delay = 250
        self.last_shot = pygame.time.get_ticks()
        self.lives = 3
        self.hidden = False
        self.hide_timer = pygame.time.get_ticks()
        self.power = 1
        self.power_timer = pygame.time.get_ticks()

    def update(self):
        ## thời gian hết hiệu lực cho vật phẩm tăng sức mạnh
        if self.power >=2 and pygame.time.get_ticks() - self.power_time > POWERUP_TIME:
            self.power -= 1
            self.power_time = pygame.time.get_ticks()

        ## hiện lại người chơi
        if self.hidden and pygame.time.get_ticks() - self.hide_timer > 1000:
            self.hidden = False
            self.rect.centerx = WIDTH / 2
            self.rect.bottom = HEIGHT - 30

        self.speedx = 0     ## khiến người chơi tĩnh tại trên màn hình theo mặc định
        ## sau đó kiểm tra xem có sự kiện nào được thực hiện cho các phím mũi tên hay không

        ## trả về danh sách các phím đang được nhấn tại thời điểm đó
        keystate = pygame.key.get_pressed()     
        if keystate[pygame.K_LEFT]:
            self.speedx = -5
        elif keystate[pygame.K_RIGHT]:
            self.speedx = 5

        # Bắn vũ khí bằng cách giữ phím cách
        if keystate[pygame.K_SPACE]:
            self.shoot()

        ## kiểm tra biên giới bên trái và phải
        if self.rect.right > WIDTH:
            self.rect.right = WIDTH
        if self.rect.left < 0:
            self.rect.left = 0

        self.rect.x += self.speedx

    def shoot(self):
        ## xác định vị trí đạn xuất hiện
        now = pygame.time.get_ticks()
        if now - self.last_shot > self.shoot_delay:
            self.last_shot = now
            if self.power == 1:
                bullet = Bullet(self.rect.centerx, self.rect.top)
                all_sprites.add(bullet)
                bullets.add(bullet)
                shooting_sound.play()
            if self.power == 2:
                bullet1 = Bullet(self.rect.left, self.rect.centery)
                bullet2 = Bullet(self.rect.right, self.rect.centery)
                all_sprites.add(bullet1)
                all_sprites.add(bullet2)
                bullets.add(bullet1)
                bullets.add(bullet2)
                shooting_sound.play()

            """ TĂNG SỨC MẠNH """
            if self.power >= 3:
                bullet1 = Bullet(self.rect.left, self.rect.centery)
                bullet2 = Bullet(self.rect.right, self.rect.centery)
                missile1 = Missile(self.rect.centerx, self.rect.top) # Tên lửa bắn từ trung tâm tàu
                all_sprites.add(bullet1)
                all_sprites.add(bullet2)
                all_sprites.add(missile1)
                bullets.add(bullet1)
                bullets.add(bullet2)
                bullets.add(missile1)
                shooting_sound.play()
                missile_sound.play()

    def powerup(self):
        self.power += 1
        self.power_time = pygame.time.get_ticks()

    def hide(self):
        self.hidden = True
        self.hide_timer = pygame.time.get_ticks()
        self.rect.center = (WIDTH / 2, HEIGHT + 200)


# định nghĩa kẻ thù
class Mob(pygame.sprite.Sprite):
    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        self.image_orig = random.choice(meteor_images)
        self.image_orig.set_colorkey(BLACK)
        self.image = self.image_orig.copy()
        self.rect = self.image.get_rect()
        self.radius = int(self.rect.width *.90 / 2)
        self.rect.x = random.randrange(0, WIDTH - self.rect.width)
        self.rect.y = random.randrange(-150, -100)
        _, difficulty = load_settings()
        min_speed, max_speed, _ = get_difficulty_params(difficulty)
        self.speedy = random.randrange(min_speed, max_speed)        ## để ngẫu nhiên hóa tốc độ của Mob
        self.speedx = random.randrange(-3, 3)
        self.rotation = 0
        self.rotation_speed = random.randrange(-8, 8)
        self.last_update = pygame.time.get_ticks()  ## thời điểm xoay phải xảy ra
        
    def rotate(self):
        time_now = pygame.time.get_ticks()
        if time_now - self.last_update > 50: # tính bằng mili giây
            self.last_update = time_now
            self.rotation = (self.rotation + self.rotation_speed) % 360 
            new_image = pygame.transform.rotate(self.image_orig, self.rotation)
            old_center = self.rect.center
            self.image = new_image
            self.rect = self.image.get_rect()
            self.rect.center = old_center

    def update(self):
        self.rotate()
        self.rect.x += self.speedx
        self.rect.y += self.speedy
        if (self.rect.top > HEIGHT + 10) or (self.rect.left < -25) or (self.rect.right > WIDTH + 20):
            self.rect.x = random.randrange(0, WIDTH - self.rect.width)
            self.rect.y = random.randrange(-100, -40)
            _, difficulty = load_settings()
            min_speed, max_speed, _ = get_difficulty_params(difficulty)
            self.speedy = random.randrange(min_speed, max_speed)

## định nghĩa sprite cho vật phẩm tăng sức mạnh
class Pow(pygame.sprite.Sprite):
    def __init__(self, center):
        pygame.sprite.Sprite.__init__(self)
        self.type = random.choice(['shield', 'gun'])
        self.image = powerup_images[self.type]
        self.image.set_colorkey(BLACK)
        self.rect = self.image.get_rect()
        self.rect.center = center
        self.speedy = 2

    def update(self):
        """nên xuất hiện ngay trước mặt người chơi"""
        self.rect.y += self.speedy
        if self.rect.top > HEIGHT:
            self.kill()


## định nghĩa sprite cho đạn
class Bullet(pygame.sprite.Sprite):
    def __init__(self, x, y):
        pygame.sprite.Sprite.__init__(self)
        self.image = bullet_img
        self.image.set_colorkey(BLACK)
        self.rect = self.image.get_rect()
        self.rect.bottom = y 
        self.rect.centerx = x
        self.speedy = -10

    def update(self):
        """nên xuất hiện ngay trước mặt người chơi"""
        self.rect.y += self.speedy
        if self.rect.bottom < 0:
            self.kill()


## BẮN TÊN LỬA
class Missile(pygame.sprite.Sprite):
    def __init__(self, x, y):
        pygame.sprite.Sprite.__init__(self)
        self.image = missile_img
        self.image.set_colorkey(BLACK)
        self.rect = self.image.get_rect()
        self.rect.bottom = y
        self.rect.centerx = x
        self.speedy = -10

    def update(self):
        """nên xuất hiện ngay trước mặt người chơi"""
        self.rect.y += self.speedy
        if self.rect.bottom < 0:
            self.kill()


###################################################
## Tải tất cả hình ảnh trò chơi

background = pygame.image.load(path.join(img_dir, 'starfield.png')).convert()
background_rect = background.get_rect()
## ^^ vẽ hình chữ nhật này trước tiên

player_img = pygame.image.load(path.join(img_dir, 'playerShip1_orange.png')).convert()
player_mini_img = pygame.transform.scale(player_img, (25, 19))
player_mini_img.set_colorkey(BLACK)
bullet_img = pygame.image.load(path.join(img_dir, 'laserRed16.png')).convert()
missile_img = pygame.image.load(path.join(img_dir, 'missile.png')).convert_alpha()
meteor_images = []
meteor_list = [
    'meteorBrown_big1.png',
    'meteorBrown_big2.png', 
    'meteorBrown_med1.png', 
    'meteorBrown_med3.png',
    'meteorBrown_small1.png',
    'meteorBrown_small2.png',
    'meteorBrown_tiny1.png'
]

for image in meteor_list:
    meteor_images.append(pygame.image.load(path.join(img_dir, image)).convert())

## vụ nổ thiên thạch
explosion_anim = {}
explosion_anim['lg'] = []
explosion_anim['sm'] = []
explosion_anim['player'] = []
for i in range(9):
    filename = 'regularExplosion0{}.png'.format(i)
    img = pygame.image.load(path.join(img_dir, filename)).convert()
    img.set_colorkey(BLACK)
    ## thay đổi kích thước vụ nổ
    img_lg = pygame.transform.scale(img, (75, 75))
    explosion_anim['lg'].append(img_lg)
    img_sm = pygame.transform.scale(img, (32, 32))
    explosion_anim['sm'].append(img_sm)

    ## vụ nổ của người chơi
    filename = 'sonicExplosion0{}.png'.format(i)
    img = pygame.image.load(path.join(img_dir, filename)).convert()
    img.set_colorkey(BLACK)
    explosion_anim['player'].append(img)

## tải vật phẩm tăng sức mạnh
powerup_images = {}
powerup_images['shield'] = pygame.image.load(path.join(img_dir, 'shield_gold.png')).convert()
powerup_images['gun'] = pygame.image.load(path.join(img_dir, 'bolt_gold.png')).convert()


###################################################


###################################################
### Tải tất cả âm thanh trò chơi
shooting_sound = pygame.mixer.Sound(path.join(sound_folder, 'pew.wav'))
missile_sound = pygame.mixer.Sound(path.join(sound_folder, 'rocket.ogg'))
expl_sounds = []
for sound in ['expl3.wav', 'expl6.wav']:
    expl_sounds.append(pygame.mixer.Sound(path.join(sound_folder, sound)))
## nhạc nền chính
volume, _ = load_settings()
pygame.mixer.music.set_volume(volume)      ## giảm âm lượng một chút

player_die_sound = pygame.mixer.Sound(path.join(sound_folder, 'rumble1.ogg'))
###################################################

## TODO: làm cho nhạc trò chơi lặp lại liên tục. play(loops=-1) không hoạt động
# Lỗi: 
# TypeError: play() takes no keyword arguments
#pygame.mixer.music.play()

#############################
## Vòng lặp trò chơi
running = True
menu_display = True
player_name = ""
last_mob_spawn = pygame.time.get_ticks()
while running:
    if menu_display:
        player_name = main_menu()
        pygame.mixer.music.load(path.join(sound_folder, 'tgfcoder-FrozenJam-SeamlessLoop.ogg'))
        volume, _ = load_settings()
        pygame.mixer.music.set_volume(volume)
        pygame.mixer.music.play(-1)     ## làm cho âm thanh trò chơi lặp vô hạn
        
        menu_display = False
        
        ## nhóm tất cả sprite lại để dễ cập nhật
        all_sprites = pygame.sprite.Group()
        player = Player()
        all_sprites.add(player)

        ## sinh ra một nhóm mob
        mobs = pygame.sprite.Group()
        for i in range(8):      ## 8 mob
            newmob()

        ## nhóm cho đạn
        bullets = pygame.sprite.Group()
        powerups = pygame.sprite.Group()

        #### Biến bảng điểm
        score = 0
        last_mob_spawn = pygame.time.get_ticks()
        
    #1 Xử lý đầu vào/sự kiện
    clock.tick(FPS)     ## làm cho vòng lặp chạy với tốc độ đồng đều
    for event in pygame.event.get():        # lấy tất cả các sự kiện đã xảy ra và theo dõi chúng
        ## lắng nghe nút X ở góc trên
        if event.type == pygame.QUIT:
            running = False

        ## Nhấn ESC để thoát trò chơi
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False

    #2 Cập nhật
    all_sprites.update()

    ## sinh mob mới dựa trên độ khó
    _, difficulty = load_settings()
    _, _, spawn_rate = get_difficulty_params(difficulty)
    if pygame.time.get_ticks() - last_mob_spawn > spawn_rate * 1000:
        newmob()
        last_mob_spawn = pygame.time.get_ticks()

    ## kiểm tra xem đạn có trúng mob không
    ## bây giờ chúng ta có một nhóm đạn và một nhóm mob
    hits = pygame.sprite.groupcollide(mobs, bullets, True, True)
    ## bây giờ khi chúng ta xóa phần tử mob khi trúng đạn, chúng ta cần sinh lại chúng
    ## vì sẽ không còn phần tử mob nào
    for hit in hits:
        score += 50 - hit.radius         ## cho điểm khác nhau khi bắn trúng thiên thạch lớn và nhỏ
        random.choice(expl_sounds).play()
        expl = Explosion(hit.rect.center, 'lg')
        all_sprites.add(expl)
        if random.random() > 0.9:
            pow = Pow(hit.rect.center)
            all_sprites.add(pow)
            powerups.add(pow)
        newmob()        ## sinh một mob mới

    ## kiểm tra xem người chơi có va chạm với mob không
    hits = pygame.sprite.spritecollide(player, mobs, True, pygame.sprite.collide_circle)        ## trả về danh sách, True làm cho phần tử mob biến mất
    for hit in hits:
        player.shield -= hit.radius * 2
        expl = Explosion(hit.rect.center, 'sm')
        all_sprites.add(expl)
        newmob()
        if player.shield <= 0: 
            player_die_sound.play()
            death_explosion = Explosion(player.rect.center, 'player')
            all_sprites.add(death_explosion)
            player.hide()
            player.lives -= 1
            player.shield = 100

    ## nếu người chơi trúng vật phẩm tăng sức mạnh
    hits = pygame.sprite.spritecollide(player, powerups, True)
    for hit in hits:
        if hit.type == 'shield':
            player.shield += random.randrange(10, 30)
            if player.shield >= 100:
                player.shield = 100
        if hit.type == 'gun':
            player.powerup()

    ## nếu người chơi chết và vụ nổ đã kết thúc, kết thúc trò chơi
    if player.lives == 0 and not death_explosion.alive():
        highscore_name, highscore_value = save_highscore(player_name, score)
        action, player_name = show_game_over(score, highscore_name, highscore_value, player_name)
        if action == "menu":
            menu_display = True
        elif action == "replay":
            menu_display = False
            pygame.mixer.music.load(path.join(sound_folder, 'tgfcoder-FrozenJam-SeamlessLoop.ogg'))
            volume, _ = load_settings()
            pygame.mixer.music.set_volume(volume)
            pygame.mixer.music.play(-1)
            all_sprites = pygame.sprite.Group()
            player = Player()
            all_sprites.add(player)
            mobs = pygame.sprite.Group()
            for i in range(8):
                newmob()
            bullets = pygame.sprite.Group()
            powerups = pygame.sprite.Group()
            score = 0
            last_mob_spawn = pygame.time.get_ticks()
            ready = pygame.mixer.Sound(path.join(sound_folder,'getready.ogg'))
            ready.play()
            screen.fill(BLACK)
            draw_text(screen, "SẴN SÀNG!", 40, WIDTH/2, HEIGHT/2)
            pygame.display.update()
            pygame.time.wait(1000)

    #3 Vẽ/hiển thị
    screen.fill(BLACK)
    ## vẽ hình ảnh starfield.png
    screen.blit(background, background_rect)

    all_sprites.draw(screen)
    draw_text(screen, str(score), 18, WIDTH / 2, 10)     ## cách màn hình 10px
    draw_shield_bar(screen, 5, 5, player.shield)

    # Vẽ mạng sống
    draw_lives(screen, WIDTH - 100, 5, player.lives, player_mini_img)

    ## Hoàn tất sau khi vẽ mọi thứ lên màn hình
    pygame.display.flip()       

pygame.quit()
