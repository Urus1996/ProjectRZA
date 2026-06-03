# Example of launching a mini-game:
label blackout_from_menu:

    $ start_blackout_from_main_menu = True

    hide screen main_menu
    scene black with fade

    # The game call itself
    call blackout_game(True) from _call_blackout_game

    return

label blackout_with_character(name_of_opponent):

    $ start_blackout_from_main_menu = False

    # hide screen main_menu
    scene black with fade

    # The game call itself
    call blackout_game(False, name_of_opponent) from _call_blackout_game_1
