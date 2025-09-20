import os
import sys
import pygame
import pytmx

def resource_path(relative_path):
    """ Получает абсолютный путь к ресурсу, работает и в .exe, и в IDE """
    try:
        # PyInstaller создает временную папку и сохраняет путь в _MEIPASS
        base_path = sys._MEIPASS
    except AttributeError:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)

class Sokoban:

    def __init__(self):
        pygame.init()
        self.initialize_screen()
        self.initialize_images()
        self.initialize_sound()
        self.running = True
        self.current_screen = "main_menu"
        self.settings_current_screen = None
        self.move = None
        self.moves_count = 0
        self.dir = "down"
        self.level = None
        self.load = False
        self.off_on_sound = True
        self.main_sound.play(-1, fade_ms=1000)
        self.font = pygame.font.Font(resource_path("font/WANTED.ttf"), 110)

    def initialize_screen(self):
        self.screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
        pygame.display.set_caption("Sokoban")
        pygame.display.set_icon(pygame.image.load(resource_path("sprites/icon_face.png")))

    def launch(self):
        while self.running:
            self.handle_events()
            self.update_logic()
            self.update_screen()

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            if self.current_screen == "main_menu":
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if self.button_exit_rect.collidepoint(event.pos):
                        self.click_sound.play()
                        self.running = False
                    elif self.button_play_rect.collidepoint(event.pos):
                        self.click_sound.play()
                        self.current_screen = "levels_menu"
                    elif self.button_settings_rect.collidepoint(event.pos):
                        self.click_sound.play()
                        self.settings_current_screen = self.current_screen
                        self.current_screen = "settings"
            elif self.current_screen == "levels_menu":
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if self.btn_home_rect.collidepoint(event.pos):
                        self.current_screen = "main_menu"
                        self.click_sound.play()
                    elif self.btn_back_rect.collidepoint(event.pos):
                        self.click_sound.play()
                        self.current_screen = "main_menu"
                    elif self.button_settings_rect.collidepoint(event.pos):
                        self.click_sound.play()
                        self.settings_current_screen = self.current_screen
                        self.current_screen = "settings"
                    else:
                        for i, rect in enumerate(self.btns_lvls_rects):
                            if rect.collidepoint(event.pos):
                                self.click_sound.play()
                                self.level = i + 1
                                self.current_screen = "level"
                                self.load = True
            elif self.current_screen == "level":
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if self.btn_home_rect.collidepoint(event.pos):
                        self.click_sound.play()
                        self.current_screen = "main_menu"
                    elif self.btn_back_rect.collidepoint(event.pos):
                        self.click_sound.play()
                        self.current_screen = "levels_menu"
                    elif self.button_settings_rect.collidepoint(event.pos):
                        self.click_sound.play()
                        self.settings_current_screen = self.current_screen
                        self.current_screen = "settings"
                    elif self.btn_restart_rect.collidepoint(event.pos):
                        self.click_sound.play()
                        self.load = True
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_w or event.key == pygame.K_UP:
                        self.move = "up"
                    elif event.key == pygame.K_s or event.key == pygame.K_DOWN:
                        self.move = "down"
                    elif event.key == pygame.K_a or event.key == pygame.K_LEFT:
                        self.move = "left"
                    elif event.key == pygame.K_d or event.key == pygame.K_RIGHT:
                        self.move = "right"
                if self.victory:
                    self.current_screen = "victory"
            elif self.current_screen == "victory":
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if self.btn_select_lvl_rect.collidepoint(event.pos):
                        self.click_sound.play()
                        self.current_screen = "levels_menu"
                    elif self.btn_home_rect.collidepoint(event.pos):
                        self.click_sound.play()
                        self.current_screen = "main_menu"
                    elif self.btn_next_rect.collidepoint(event.pos):
                        if self.level < 15:
                            self.level += 1
                            self.load = True
                            self.current_screen = "level"
                        else:
                            self.current_screen = "levels_menu"
                        self.click_sound.play()
            elif self.current_screen == "settings":
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if self.btn_home_rect.collidepoint(event.pos):
                        self.current_screen = "main_menu"
                        self.click_sound.play()
                    elif self.btn_back_rect.collidepoint(event.pos):
                        self.click_sound.play()
                        self.current_screen = self.settings_current_screen
                    elif self.btn_on_rect.collidepoint(event.pos):
                        if not self.off_on_sound:
                            self.click_sound.play()
                            self.off_on_sound = True
                            self.main_sound.play(-1, fade_ms=1000)
                    elif self.btn_off_rect.collidepoint(event.pos):
                        if self.off_on_sound:
                            self.click_sound.play()
                            self.off_on_sound = False
                            self.main_sound.fadeout(1000)
    def initialize_images(self):

        self.player_down_img = pygame.image.load(resource_path("character_box/player_down.png")).convert_alpha()

        self.player_up_img = pygame.image.load(resource_path("character_box/player_up.png")).convert_alpha()

        self.player_left_img = pygame.image.load(resource_path("character_box/player_left.png")).convert_alpha()

        self.player_right_img = pygame.image.load(resource_path("character_box/player_right.png")).convert_alpha()

        self.box_img = pygame.image.load(resource_path("character_box/box.png")).convert_alpha()

    def initialize_sound(self):
        pygame.mixer.init()

        self.main_sound = pygame.mixer.Sound(resource_path("sound/Hill_Climb_Racing.mp3"))
        self.main_sound.set_volume(0.3)

        self.click_sound = pygame.mixer.Sound(resource_path("sound/click.mp3"))
        self.click_sound.set_volume(0.1)

        self.step_sound = pygame.mixer.Sound(resource_path("sound/step.mp3"))
        self.step_sound.set_volume(0.1)

    def update_logic(self):
        if self.move:
            self.step_sound.play()
            if self.move == "up":
                self.dir = "up"
                self.update_move_up()
            elif self.move == "down":
                self.dir = "down"
                self.update_move_down()
            elif self.move == "left":
                self.dir = "left"
                self.update_move_left()
            elif self.move == "right":
                self.dir = "right"
                self.update_move_right()
            self.move = None
            self.check_victory()
    def update_move_up(self):
        x, y = self.player_pos
        new_pos = (x, y - 1)

        walls_layer = self.tmx_data.get_layer_by_name("landscape")
        if walls_layer.data[new_pos[1]][new_pos[0]] != 0:
            return

        if new_pos in self.box_positions:
            box_new_pos = (new_pos[0], new_pos[1] - 1)

            if walls_layer.data[box_new_pos[1]][box_new_pos[0]] != 0:
                return

            if box_new_pos in self.box_positions:
                return

            self.box_positions.remove(new_pos)
            self.box_positions.append(box_new_pos)

        self.player_pos = new_pos
        self.moves_count += 1
    def update_move_down(self):
        x, y = self.player_pos
        new_pos = (x, y + 1)

        walls_layer = self.tmx_data.get_layer_by_name("landscape")
        if walls_layer.data[new_pos[1]][new_pos[0]] != 0:
            return

        if new_pos in self.box_positions:
            box_new_pos = (new_pos[0], new_pos[1] + 1)

            if walls_layer.data[box_new_pos[1]][box_new_pos[0]] != 0:
                return

            if box_new_pos in self.box_positions:
                return

            self.box_positions.remove(new_pos)
            self.box_positions.append(box_new_pos)

        self.player_pos = new_pos
        self.moves_count += 1

    def update_move_left(self):
        x, y = self.player_pos
        new_pos = (x - 1, y)

        walls_layer = self.tmx_data.get_layer_by_name("landscape")
        if walls_layer.data[new_pos[1]][new_pos[0]] != 0:
            return

        if new_pos in self.box_positions:
            box_new_pos = (new_pos[0] - 1, new_pos[1])

            if walls_layer.data[box_new_pos[1]][box_new_pos[0]] != 0:
                return

            if box_new_pos in self.box_positions:
                return

            self.box_positions.remove(new_pos)
            self.box_positions.append(box_new_pos)

        self.player_pos = new_pos
        self.moves_count += 1

    def update_move_right(self):
        x, y = self.player_pos
        new_pos = (x + 1, y)

        walls_layer = self.tmx_data.get_layer_by_name("landscape")
        if walls_layer.data[new_pos[1]][new_pos[0]] != 0:
            return

        if new_pos in self.box_positions:
            box_new_pos = (new_pos[0] + 1, new_pos[1])

            if walls_layer.data[box_new_pos[1]][box_new_pos[0]] != 0:
                return

            if box_new_pos in self.box_positions:
                return

            self.box_positions.remove(new_pos)
            self.box_positions.append(box_new_pos)

        self.player_pos = new_pos
        self.moves_count += 1

    def check_victory(self):
        self.victory = True
        targets_layer = self.tmx_data.get_layer_by_name("targets")
        for y, row in enumerate(targets_layer.data):
            for x, tile_id in enumerate(row):
                if tile_id != 0 and (x, y) not in self.box_positions:
                    self.victory = False
                    return

    def update_screen(self):
        if self.current_screen == "main_menu":
            self.draw_main_menu()
        elif self.current_screen == "levels_menu":
            self.draw_levels_menu()
        elif self.current_screen == "level":
            self.draw_map()
        elif self.current_screen == "victory":
            self.draw_map()
            self.draw_victory_screen()
        elif self.current_screen == "settings":
            self.draw_settings_menu()
        pygame.display.flip()

    def draw_main_menu(self):
        screen_width, screen_height = self.screen.get_size()

        # кнопки
        button_play = pygame.image.load(resource_path("sprites/btns/btn_play.png")).convert_alpha()
        button_exit = pygame.image.load(resource_path("sprites/btns/btn_exit.png")).convert_alpha()

        button_play = pygame.transform.scale(button_play, (int(screen_width * 0.2), int(screen_height * 0.18)))
        button_exit = pygame.transform.scale(button_exit, (int(screen_width * 0.13), int(screen_height * 0.11)))

        self.button_play_rect = button_play.get_rect(center=(screen_width // 2 + int(screen_width * 0.075), screen_height // 2 + int(screen_height * 0.018)))
        self.button_exit_rect = button_exit.get_rect(center=(screen_width // 2 + int(screen_width * 0.11), screen_height // 2 + int(screen_height * 0.177)))

        # затемнение
        dark_overlay = pygame.image.load(resource_path("sprites/background_main_menu/black_bg.png")).convert_alpha()
        dark_overlay = pygame.transform.scale(dark_overlay, (screen_width, screen_height))  # Растягиваем под экран

        # основной фон
        bg_frames = [pygame.image.load(resource_path(f'sprites/background_main_menu/background{i}.png')).convert_alpha() for i in range(1, 10)]
        scaled_bg_frames = [pygame.transform.scale(frame, (screen_width, screen_height)) for frame in bg_frames]
        frame_index = (pygame.time.get_ticks() // 700) % len(bg_frames)

        self.screen.blit(scaled_bg_frames[frame_index], (0, 0))

        self.screen.blit(dark_overlay, (0, 0))

        self.screen.blit(button_play, self.button_play_rect.topleft)
        self.screen.blit(button_exit, self.button_exit_rect.topleft)
        self.draw_settings_btn("menu")

    def draw_levels_menu(self):
        screen_width, screen_height = self.screen.get_size()
        # фон для меню уровней
        levels_bg = pygame.image.load(resource_path("sprites/level_menu.png")).convert_alpha()
        levels_bg = pygame.transform.scale(levels_bg, (screen_width, screen_height))

        self.screen.blit(levels_bg, (0, 0))

        #кнопки с уровнями
        boxes_sprt_list = pygame.image.load(resource_path("sprites/btns/boxes_spite_list-sheet.png")).convert_alpha()
        btns_lvls = []
        for i in range(15):
            button = boxes_sprt_list.subsurface(i * 12, 0, 12, 15)
            btns_lvls.append(button)

        for i in range(15):
            btns_lvls[i] = pygame.transform.scale(btns_lvls[i], (int(screen_width * 0.035), int(screen_height * 0.075)))

        self.btns_lvls_rects = []

        positions = [
            (0.255, 0.078), (0.38, 0.233), (0.505, 0.078), (0.63, 0.233), (0.713, 0.078),
            (0.755, 0.385), (0.63, 0.54), (0.505, 0.385), (0.38, 0.54), (0.255, 0.385),
            (0.213, 0.693), (0.338, 0.848), (0.463, 0.693), (0.588, 0.848), (0.713, 0.693)
        ]

        for i, (px, py) in enumerate(positions):
            x = int(screen_width * px)
            y = int(screen_height * py)
            rect = btns_lvls[i].get_rect(topleft=(x, y))
            self.btns_lvls_rects.append(rect)

            # Отрисовываем кнопки
            self.screen.blit(btns_lvls[i], rect.topleft)

        self.draw_help_btns()
        self.draw_settings_btn("rest")

    def draw_map(self):
        screen_width, screen_height = self.screen.get_size()

        if self.load:
            self.dir = "down"
            self.moves_count = 0
            self.victory = False
            selected_level = resource_path(f"maps/level_{self.level}.tmx")
            self.tmx_data = pytmx.load_pygame(selected_level)
            self.load_level_objects()
            self.load = False

        self.scale_x = screen_width / (30 * 64)
        self.scale_y = screen_height / (17 * 64)

        for layer in self.tmx_data.visible_layers:
            if isinstance(layer, pytmx.TiledTileLayer):
                for x, y, gid in layer:
                    tile = self.tmx_data.get_tile_image_by_gid(gid)
                    if tile:
                        tile = tile.convert_alpha()
                        tile = pygame.transform.scale(tile, (int(self.tmx_data.tilewidth * self.scale_x) + 1, int(self.tmx_data.tileheight * self.scale_y) + 1))

                        pos_x = int(x * self.tmx_data.tilewidth * self.scale_x) // 1
                        pos_y = int(y * self.tmx_data.tileheight * self.scale_y) // 1

                        self.screen.blit(tile, (pos_x, pos_y))

        #рисуем ящики
        self.box_img = pygame.transform.scale(self.box_img,
                                              (int(self.tmx_data.tilewidth * self.scale_x),
                                               int(self.tmx_data.tileheight * self.scale_y)))
        for bx, by in self.box_positions:
            self.screen.blit(self.box_img,
                             (int(bx * self.tmx_data.tilewidth * self.scale_x),
                              int(by * self.tmx_data.tileheight * self.scale_y)))
        #рисуем персонажа
        if self.player_pos:
            px, py = self.player_pos
            self.player_up_img = pygame.transform.scale(self.player_up_img,
                                                          (int(self.tmx_data.tilewidth * self.scale_x),
                                                           int(self.tmx_data.tileheight * self.scale_y + self.tmx_data.tileheight * 0.13)))

            self.player_down_img = pygame.transform.scale(self.player_down_img,
                                                          (int(self.tmx_data.tilewidth * self.scale_x),
                                                           int(self.tmx_data.tileheight * self.scale_y + self.tmx_data.tileheight * 0.13)))

            self.player_left_img = pygame.transform.scale(self.player_left_img,
                                                          (int(self.tmx_data.tilewidth * self.scale_x),
                                                           int(self.tmx_data.tileheight * self.scale_y + self.tmx_data.tileheight * 0.13)))

            self.player_right_img = pygame.transform.scale(self.player_right_img,
                                                          (int(self.tmx_data.tilewidth * self.scale_x),
                                                           int(self.tmx_data.tileheight * self.scale_y + self.tmx_data.tileheight * 0.13)))
            if self.dir == "up":
                self.screen.blit(self.player_up_img,
                                 (int(px * self.tmx_data.tilewidth * self.scale_x),
                                  int(py * self.tmx_data.tileheight * self.scale_y - self.tmx_data.tileheight * 0.13)))
            elif self.dir == "down":
                self.screen.blit(self.player_down_img,
                                 (int(px * self.tmx_data.tilewidth * self.scale_x),
                                  int(py * self.tmx_data.tileheight * self.scale_y - self.tmx_data.tileheight * 0.13)))
            elif self.dir == "left":
                self.screen.blit(self.player_left_img,
                                 (int(px * self.tmx_data.tilewidth * self.scale_x),
                                  int(py * self.tmx_data.tileheight * self.scale_y - self.tmx_data.tileheight * 0.13)))
            elif self.dir == "right":
                self.screen.blit(self.player_right_img,
                                 (int(px * self.tmx_data.tilewidth * self.scale_x),
                                  int(py * self.tmx_data.tileheight * self.scale_y - self.tmx_data.tileheight * 0.13)))

        self.draw_help_btns()
        self.draw_settings_btn("rest")
        self.draw_btn_restart()

    def draw_settings_menu(self):
        screen_width, screen_height = self.screen.get_size()

        #фон
        settings_background = pygame.image.load(resource_path(f"sprites/settings/settings_menu.png")).convert_alpha()

        settings_background = pygame.transform.scale(settings_background, (screen_width, screen_height))

        self.screen.blit(settings_background, (0, 0))

        self.draw_help_btns()
        self.draw_on_off_btns()
    def draw_victory_screen(self):
        screen_width, screen_height = self.screen.get_size()

        win_frames = [pygame.image.load(resource_path(f'sprites/win_screen/win_screen_{i}.png')).convert_alpha() for i in range(1, 5)]
        scaled_win_frames = [pygame.transform.scale(frame, (screen_width, screen_height)) for frame in win_frames]
        frame_index = (pygame.time.get_ticks() // 200) % len(win_frames)

        self.screen.blit(scaled_win_frames[frame_index], (0, 0))

        self.draw_victory_btns()

    def load_level_objects(self):
        self.player_pos = None
        self.box_positions = []

        for obj in self.tmx_data.objects:
            if obj.name == "Player":
                self.player_pos = (int(obj.x // self.tmx_data.tilewidth), int(obj.y // self.tmx_data.tileheight))
            elif obj.name == "Box":
                pos = (int(obj.x // self.tmx_data.tilewidth), int(obj.y // self.tmx_data.tileheight))
                self.box_positions.append(pos)

    def draw_help_btns(self):
        screen_width, screen_height = self.screen.get_size()
        #главное меню
        btn_home = pygame.image.load(resource_path("sprites/btns/btn_home.png")).convert_alpha()
        btn_home = pygame.transform.scale(btn_home, (int(screen_width * 0.08), int(screen_height * 0.145)))

        self.btn_home_rect = btn_home.get_rect(topright=(screen_width * 0.99, screen_height * 0.01))

        self.screen.blit(btn_home, self.btn_home_rect.topleft)
        #назад
        btn_back = pygame.image.load(resource_path("sprites/btns/btn_back.png")).convert_alpha()
        btn_back = pygame.transform.scale(btn_back, (int(screen_width * 0.08), int(screen_height * 0.145)))

        self.btn_back_rect = btn_back.get_rect(topleft=(screen_width * 0.01, screen_height * 0.01))

        self.screen.blit(btn_back, self.btn_back_rect.topleft)

    def draw_btn_restart(self):
        screen_width, screen_height = self.screen.get_size()

        btn_restart = pygame.image.load(resource_path("sprites/btns/btn_restart.png")).convert_alpha()
        btn_restart = pygame.transform.scale(btn_restart, (int(screen_width * 0.08), int(screen_height * 0.145)))

        self.btn_restart_rect = btn_restart.get_rect(topleft=(screen_width * 0.01, screen_height * 0.19))

        self.screen.blit(btn_restart, self.btn_restart_rect)

        moves = pygame.image.load(resource_path("sprites/moves.png"))
        moves = pygame.transform.scale(moves, (int(screen_width * 0.1), int(screen_height * 0.065 )))
        self.screen.blit(moves, (screen_width * 0.0105, screen_height * 0.37))


        moves_text = self.font.render(f"{self.moves_count}", True, (255, 255, 255))
        self.screen.blit(moves_text, (screen_width * 0.0105, screen_height * 0.4))

    def draw_settings_btn(self, position):
        #настройки
        screen_width, screen_height = self.screen.get_size()
        button_settings = pygame.image.load(resource_path("sprites/btns/btn_settings.png")).convert_alpha()

        if position == "menu":
            button_settings = pygame.transform.scale(button_settings,
                                                     (int(screen_width * 0.065), int(screen_height * 0.11)))
            self.button_settings_rect = button_settings.get_rect(center=(screen_width // 2 + int(screen_width * 0.0075), screen_height // 2 + int(screen_height * 0.177)))
        elif position == "rest":
            button_settings = pygame.transform.scale(button_settings,
                                                     (int(screen_width * 0.08), int(screen_height * 0.145)))
            self.button_settings_rect = button_settings.get_rect(topright=(screen_width * 0.99, screen_height * 0.19))

        self.screen.blit(button_settings, self.button_settings_rect.topleft)

    def draw_victory_btns(self):
        screen_width, screen_height = self.screen.get_size()
        #домой
        btn_home = pygame.image.load(resource_path("sprites/btns/btn_home.png")).convert_alpha()
        btn_home = pygame.transform.scale(btn_home, (int(screen_width * 0.08), int(screen_height * 0.145)))

        self.btn_home_rect = btn_home.get_rect(topleft=(screen_width * 0.72, screen_height * 0.6))

        self.screen.blit(btn_home, self.btn_home_rect.topleft)
        #следующий уровень
        btn_next = pygame.image.load(resource_path("sprites/btns/btn_next.png")).convert_alpha()
        btn_next = pygame.transform.scale(btn_next, (int(screen_width * 0.08), int(screen_height * 0.145)))

        self.btn_next_rect = btn_next.get_rect(topleft=(screen_width * 0.62, screen_height * 0.6))

        self.screen.blit(btn_next, self.btn_next_rect.topleft)
        #меню уровней
        btn_select_lvl = pygame.image.load(resource_path("sprites/btns/btn_select_lvl.png")).convert_alpha()
        btn_select_lvl = pygame.transform.scale(btn_select_lvl, (int(screen_width * 0.2), int(screen_height * 0.145)))

        self.btn_select_lvl_rect = btn_select_lvl.get_rect(topleft=(screen_width * 0.4, screen_height * 0.6))

        self.screen.blit(btn_select_lvl, self.btn_select_lvl_rect.topleft)

    def draw_on_off_btns(self):
        screen_width, screen_height = self.screen.get_size()

        btn_on = pygame.image.load(resource_path("sprites/btns/btn_on.png")).convert_alpha()
        btn_on = pygame.transform.scale(btn_on, (int(screen_width * 0.125), int(screen_height * 0.165)))
        self.btn_on_rect = btn_on.get_rect(topleft=(screen_width // 2, screen_height // 2 - screen_height * 0.25))
        self.screen.blit(btn_on, self.btn_on_rect.topleft)

        btn_off = pygame.image.load(resource_path("sprites/btns/btn_off.png")).convert_alpha()
        btn_off = pygame.transform.scale(btn_off, (int(screen_width * 0.125), int(screen_height * 0.165)))
        self.btn_off_rect = btn_off.get_rect(topleft=(screen_width // 2 + screen_width * 0.225, screen_height // 2 - screen_height * 0.25))
        self.screen.blit(btn_off, self.btn_off_rect.topleft)

        #стрелка
        arrow_frames = [pygame.image.load(resource_path(f"sprites/settings/arrow_{i}.png")).convert_alpha() for i in range(1, 3)]
        scaled_arrow_frames = [pygame.transform.scale(frame, (int(screen_width * 0.125), int(screen_height * 0.15))) for frame in arrow_frames]
        frame_index = (pygame.time.get_ticks() // 500) % len(arrow_frames)

        if self.off_on_sound:
            self.screen.blit(scaled_arrow_frames[frame_index], (screen_width // 2, screen_height // 2 - screen_height * 0.45))
        else:
            self.screen.blit(scaled_arrow_frames[frame_index], (screen_width // 2 + screen_width * 0.225, screen_height // 2 - screen_height * 0.45))

    def __del__(self):
        pygame.quit()