# Неосновные фоны
image white_bg = Solid("#FFFFFF")

# Музыка
define audio.track_1 = "audio/music/track_1.ogg"
define audio.track_2 = "audio/music/track_2.ogg"
define audio.track_3 = "audio/music/track_3_peredelat.ogg"
define audio.server_room_noise = "audio/music/server_room_noise.ogg"
define audio.blackout_music_1 = "audio/music/blackout_music_1.ogg"

# Звуки
define audio.deafening_in_ears = "audio/sounds/deafening_in_ears.ogg"
define audio.door_closing = "audio/sounds/door_closing.ogg"
define audio.door_opening = "audio/sounds/door_opening.ogg"
define audio.selector = "audio/sounds/selector.ogg"
define audio.take_1 = "audio/sounds/take_1.ogg"
define audio.walkie_talkie_1 = "audio/sounds/walkie_talkie_1.ogg"
define audio.walkie_talkie_2 = "audio/sounds/walkie_talkie_2.ogg"
define audio.phone_vibration = "audio/sounds/phone_vibration.ogg"
define audio.open_steel_door = "audio/sounds/open_steel_door.ogg"
define audio.keyboard_typing = "audio/sounds/keyboard_typing.ogg"
define audio.steps_on_floor = "audio/sounds/steps_on_floor.ogg"
define audio.item_falling_to_floor = "audio/sounds/item_falling_to_floor.ogg"

# Размещение фона на весь экран
transform fullscreen:
    zoom 1.5
    xalign 1
    yalign 1

transform fullscreen_option_2:
    zoom 1.17
    xalign 1
    yalign 1

transform fullscreen_option_3:
    zoom 0.49
    xalign 1
    yalign 1

transform fullscreen_option_4:
    zoom 1.18
    xalign 1
    yalign 1

transform fullscreen_option_5:
    zoom 1.25
    xalign 1
    yalign 1

transform fullscreen_option_6:
    zoom 2.1
    xalign 1
    yalign 1

# Размещение персонажа одинакового формата
transform resize_character:
    zoom 0.8
    xalign 0.5
    yalign 1.0  # чтобы персонаж стоял на "земле"

transform resize_character_left:
    zoom 0.8
    xalign 0.1
    yalign 1.0

transform resize_character_right:
    zoom 0.8
    xalign 0.9
    yalign 1.0

transform resize_character_option_1:
    zoom 0.9
    xalign 0.5
    yalign 1.0

transform resize_character_option_2:
    zoom 1.1
    xalign 0.5
    yalign 0.2

# Объекты для заданий
image karina_task_1 = "act I/task objects/karina_task_1.webp"
image anton_alekseevich_task_1 = "act I/task objects/anton_alekseevich_task_1.webp"
image anton_alekseevich_task_2 = "act I/task objects/anton_alekseevich_task_2.webp"
image anton_alekseevich_task_2_option_1 = "act I/task objects/anton_alekseevich_task_2_option_1.webp"
image anton_alekseevich_task_2_option_2 = "act I/task objects/anton_alekseevich_task_2_option_2.webp"
image anton_alekseevich_task_2_option_3 = "act I/task objects/anton_alekseevich_task_2_option_3.webp"

# Персонажи
define tatyana_gennadievna = Character("Татьяна Геннадьевна", color="#008b8b")
define main_character = Character("Вы")
define call_panel = Character("Панель связи", color="#ffffff")
define kassirsha = Character("Кассирша", color="#ffffff")
define main_character_thoughts = Character(None, what_italic=True)
define anton_alekseevich = Character("Антон Алексеевич", color="#4169e1")
define fake_security_guard = Character("Охранник", color="#a50000")
define alina_from_substation = Character("Алина", color="#ffb6c1")
define dmitriy_alekseevich = Character("Дмитрий Алексеевич", color="#8fbc8f")
define sofonov = Character("Андрей Борисович Софонов", color="#c0c0c0")
define maks = Character("Макс", color="#00a52f")
define nurse = Character("Медсестра", color="#ffffff")
define karina = Character("Карина", color="#ffb6c1")
define walkie_talkie = Character("Рация", color="#ffffff")
define system = Character("Система", color="#ec896b")

define nvl_text = Character("", kind=nvl, what_text_align=0.5, what_xalign=0.5)

# Прочие переменные
define quick_dissolve = Dissolve(0.1)
define slowly_dissolve = Dissolve(1.5)
default special_case = False
default nvl_custom_bg = "gui/nvl.png"  # стандартный фон в режиме nvl

# Переменные для БЛЭКАУТА
default blackout_opponent_name = "Соперник"
default start_blackout_from_main_menu = False

# Переменные для сюжета
default false_answer_count_for_character_reaction = 0
default voltage_skachki_true = False
default voltage_skachki_false_APV_cause = False
default voltage_skachki_false_SV_cause = False
default karina_damaged = False
default maks_damaged = False
default reserve_generator_result = False
default reserve_generator_result_false_increace_current = False
default reserve_generator_result_false_lower_current = False