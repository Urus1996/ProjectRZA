python early hide:

    # warper for animating cards assembling into bits
    @renpy.atl_warper
    def beat_card_warper(t):
        if t < 0.5:
            t *= 2
            return 0.5 * t * t * t
        t = 2*t - 2
        if t > 0.8:
            t *= 2
        return 0.5 * (t * t * t + 2)

define blackout_music_1 = "audio/music/blackout_music_1.ogg"
define blackout_music_2 = "audio/music/blackout_music_2.ogg"
define blackout_music_3 = "audio/music/blackout_music_3.ogg"
define blackout_music_4 = "audio/music/blackout_music_4.ogg"
define blackout_music_5 = "audio/music/blackout_music_5.ogg"
define silence_10s = "audio/music/silence_10s.ogg"
define music_loop = []
define is_attack_phase = False
default show_help = False
default selected_card_index = -1  # -1 означает, что ни одна карта не выбрана
define hovered_card = None
define hovered_card_index = -1
define previous_hovered_index = -1
default hidden_buttons = set()
default turn_finished = False

label setup_music_loop:
    python:
        music_loop = []
        tracks = [blackout_music_1, blackout_music_2, blackout_music_3, blackout_music_4, blackout_music_5]
        random.shuffle(tracks)
        
        for track in tracks:
            music_loop.append(track)    # Добавляем трек
            music_loop.append(silence_10s)  # Добавляем паузу после трека
    
    return

label blackout_end_effect:
    scene black with fade
    stop music fadeout 1.5
    $ renpy.full_restart()

# Функции инициализации
init python:
        
    from enum import Enum
    from typing import List, Optional, Dict, Tuple 
    import random
    import time

    def end_game():
        global start_blackout_from_main_menu, blackout_opponent_name

        if not game_finished:
            renpy.hide_screen("blackout_game_interface")
            renpy.hide_screen("game_chains")
            if start_blackout_from_main_menu:
                renpy.call("blackout_end_effect")
            else:
                if blackout_opponent_name == "Карина":
                    renpy.jump("blackout_karina_exit")
                elif blackout_opponent_name == "Макс":
                    renpy.jump("blackout_maks_exit")

    def remove_card(is_ai = False, ai_selected_card_index = 0):
        global game, selected_card_index, hovered_card_index, previous_hovered_index, player_hand, ai_hand

        if is_ai:
            game.players[1].hand.pop(ai_selected_card_index)
            updated_hand = game.players[1].hand
            ai_hand = []
            ai_hand.extend(updated_hand)
        else:
            game.players[0].hand.pop(selected_card_index)
            updated_hand = game.players[0].hand
            player_hand = []
            player_hand.extend(updated_hand)

            selected_card_index = -1
            hovered_card_index = -1
            previous_hovered_index = -1

        renpy.restart_interaction()

    def refresh_protection_effect_numbers(chain):
        if chain.get_station_row().get_primary_object() is not None:
            chain.get_station_row().get_primary_object().get_primary_object().reset_mf_protection()
            chain.get_station_row().get_primary_object().get_primary_object().reset_ground_protection()
        if chain.get_substation_row().get_primary_object() is not None:
            chain.get_substation_row().get_primary_object().get_primary_object().reset_mf_protection()
            chain.get_substation_row().get_primary_object().get_primary_object().reset_ground_protection()
        if chain.get_load_row().get_primary_object() is not None:
            chain.get_load_row().get_primary_object().get_primary_object().reset_mf_protection()
            chain.get_load_row().get_primary_object().get_primary_object().reset_ground_protection()
        if chain.get_station_row().get_primary_object() is not None:    
            if chain.get_station_row().get_main_protection() is not None:
                if chain.get_station_row().get_main_protection().get_ability().get_protection().get_is_doubled():
                    chain.get_station_row().get_main_protection().get_ability().get_protection().set_protection_effect_number(2)
                    chain.get_station_row().get_primary_object().get_primary_object().add_mf_protection()
                    chain.get_station_row().get_primary_object().get_primary_object().add_ground_protection()
                    chain.get_station_row().get_primary_object().get_primary_object().add_mf_protection()
                    chain.get_station_row().get_primary_object().get_primary_object().add_ground_protection()
                else:
                    chain.get_station_row().get_main_protection().get_ability().get_protection().set_protection_effect_number(1)
                    chain.get_station_row().get_primary_object().get_primary_object().add_mf_protection()
                    chain.get_station_row().get_primary_object().get_primary_object().add_ground_protection()
            if chain.get_station_row().get_backup_protection() is not None:
                refresh_backup_protections(chain.get_station_row(), chain.get_substation_row(), chain.get_station_row().get_backup_protection())
            if chain.get_station_row().get_second_backup_protection() is not None:
                refresh_backup_protections(chain.get_station_row(), chain.get_substation_row(), chain.get_station_row().get_second_backup_protection())
        if chain.get_substation_row().get_primary_object() is not None:    
            if chain.get_substation_row().get_main_protection() is not None:
                if chain.get_substation_row().get_main_protection().get_ability().get_protection().get_is_doubled():
                    chain.get_substation_row().get_main_protection().get_ability().get_protection().set_protection_effect_number(2)
                    chain.get_substation_row().get_primary_object().get_primary_object().add_mf_protection()
                    chain.get_substation_row().get_primary_object().get_primary_object().add_ground_protection()
                    chain.get_substation_row().get_primary_object().get_primary_object().add_mf_protection()
                    chain.get_substation_row().get_primary_object().get_primary_object().add_ground_protection()
                else:
                    chain.get_substation_row().get_main_protection().get_ability().get_protection().set_protection_effect_number(1)
                    chain.get_substation_row().get_primary_object().get_primary_object().add_mf_protection()
                    chain.get_substation_row().get_primary_object().get_primary_object().add_ground_protection()
            if chain.get_substation_row().get_backup_protection() is not None:
                refresh_backup_protections(chain.get_substation_row(), chain.get_load_row(), chain.get_substation_row().get_backup_protection())
            if chain.get_substation_row().get_second_backup_protection() is not None:
                refresh_backup_protections(chain.get_substation_row(), chain.get_load_row(), chain.get_substation_row().get_second_backup_protection())
        if chain.get_load_row().get_primary_object() is not None:    
            if chain.get_load_row().get_main_protection() is not None:
                if chain.get_load_row().get_main_protection().get_ability().get_protection().get_is_doubled():
                    chain.get_load_row().get_main_protection().get_ability().get_protection().set_protection_effect_number(2)
                    chain.get_load_row().get_primary_object().get_primary_object().add_mf_protection()
                    chain.get_load_row().get_primary_object().get_primary_object().add_ground_protection()
                    chain.get_load_row().get_primary_object().get_primary_object().add_mf_protection()
                    chain.get_load_row().get_primary_object().get_primary_object().add_ground_protection()
                else:
                    chain.get_load_row().get_main_protection().get_ability().get_protection().set_protection_effect_number(1)
                    chain.get_load_row().get_primary_object().get_primary_object().add_mf_protection()
                    chain.get_load_row().get_primary_object().get_primary_object().add_ground_protection()
            if chain.get_load_row().get_backup_protection() is not None:
                refresh_backup_protections(chain.get_load_row(), None, chain.get_load_row().get_backup_protection())
            if chain.get_load_row().get_second_backup_protection() is not None:
                refresh_backup_protections(chain.get_load_row(), None, chain.get_load_row().get_second_backup_protection())
                              
    def refresh_backup_protections(row, subrow, observable_protection):
        if observable_protection.get_ability().get_protection().get_is_doubled():
            observable_protection.get_ability().get_protection().set_protection_effect_number(2)
            if observable_protection.get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_MF:
                row.get_primary_object().get_primary_object().add_mf_protection()
                row.get_primary_object().get_primary_object().add_mf_protection()
                if subrow is not None and subrow.get_primary_object() is not None:
                    subrow.get_primary_object().get_primary_object().add_mf_protection()
                    subrow.get_primary_object().get_primary_object().add_mf_protection()
            if observable_protection.get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_GROUND:
                row.get_primary_object().get_primary_object().add_ground_protection()
                row.get_primary_object().get_primary_object().add_ground_protection()
                if subrow is not None and subrow.get_primary_object() is not None:
                    subrow.get_primary_object().get_primary_object().add_ground_protection()
                    subrow.get_primary_object().get_primary_object().add_ground_protection()
            if observable_protection.get_ability().get_protection().get_protection_type() == ProtectionType.RZA_PROTECTION:
                row.get_primary_object().get_primary_object().add_ground_protection()
                row.get_primary_object().get_primary_object().add_ground_protection()
                row.get_primary_object().get_primary_object().add_mf_protection()
                row.get_primary_object().get_primary_object().add_mf_protection()
                if subrow is not None and subrow.get_primary_object() is not None:
                    subrow.get_primary_object().get_primary_object().add_ground_protection()
                    subrow.get_primary_object().get_primary_object().add_ground_protection()
                    subrow.get_primary_object().get_primary_object().add_mf_protection()
                    subrow.get_primary_object().get_primary_object().add_mf_protection()
        else:
            observable_protection.get_ability().get_protection().set_protection_effect_number(1)
            if observable_protection.get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_MF:
                row.get_primary_object().get_primary_object().add_mf_protection()
                if subrow is not None and subrow.get_primary_object() is not None:
                    subrow.get_primary_object().get_primary_object().add_mf_protection()
            if observable_protection.get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_GROUND:
                row.get_primary_object().get_primary_object().add_ground_protection()
                if subrow is not None and subrow.get_primary_object() is not None:
                    subrow.get_primary_object().get_primary_object().add_ground_protection()
            if observable_protection.get_ability().get_protection().get_protection_type() == ProtectionType.RZA_PROTECTION:
                row.get_primary_object().get_primary_object().add_ground_protection()
                row.get_primary_object().get_primary_object().add_mf_protection()
                if subrow is not None and subrow.get_primary_object() is not None:
                    subrow.get_primary_object().get_primary_object().add_ground_protection()
                    subrow.get_primary_object().get_primary_object().add_mf_protection()

    def end_player_turn():
        global hovered_card_index, previous_hovered_index, selected_card_index, turn_finished
        hovered_card_index = -1
        previous_hovered_index = -1
        selected_card_index = -1
        turn_finished = True
        return "end_turn"

    def init_blackout_game():
        global game, player_score, ai_score, game_finished, winner, player_hand, ai_hand
        game = Game(["Вы", blackout_opponent_name])
        game.deck = game.create_deck()
    
        # Очищаем руки игроков
        for player in game.players:
            player.hand = []
            player.score = 0
        game.players[0].chain = [Chain(), Chain(), Chain()]
        game.players[1].chain = [Chain(True), Chain(True), Chain(True)]
        player_score = 0
        ai_score = 0
        game_finished = False
        winner = None
        player_hand = []
        ai_hand = []

    def place_card_in_slot(chain_row, selected_slot_index, chain):
        global player_hand, selected_card_index, hovered_card_index, previous_hovered_index
        selected_card = game.players[0].hand[selected_card_index]

        if selected_slot_index == 0:  # Выпускник МЭИ
            if is_attack_phase:
                chain_row.set_mpei_graduate(None)
                if chain_row.get_main_protection() is not None:
                    chain_row.get_main_protection().get_ability().get_protection().set_is_immune_due_to_mpei_graduate(False)
                if chain_row.get_backup_protection() is not None:
                    chain_row.get_backup_protection().get_ability().get_protection().set_is_immune_due_to_mpei_graduate(False)
                if chain_row.get_second_backup_protection() is not None:
                    chain_row.get_second_backup_protection().get_ability().get_protection().set_is_immune_due_to_mpei_graduate(False)
            else:
                chain_row.set_mpei_graduate(selected_card)
                if chain_row.get_main_protection() is not None:
                    chain_row.get_main_protection().get_ability().get_protection().set_is_immune_due_to_mpei_graduate(True)
                if chain_row.get_backup_protection() is not None:
                    chain_row.get_backup_protection().get_ability().get_protection().set_is_immune_due_to_mpei_graduate(True)
                if chain_row.get_second_backup_protection() is not None:
                    chain_row.get_second_backup_protection().get_ability().get_protection().set_is_immune_due_to_mpei_graduate(True)
        elif selected_slot_index == 1:  # Основная защита
            if selected_card.get_ability().get_protection() is not None:
                if (is_attack_phase and 
                not chain_row.get_main_protection().get_ability().get_protection().get_is_immune_due_to_mpei_graduate() and 
                chain_row.get_main_protection().get_ability().get_protection().get_protection_effect_number() > 0):
                    protection_effect_number = chain_row.get_main_protection().get_ability().get_protection().get_protection_effect_number()
                    chain_row.get_main_protection().get_ability().get_protection().set_protection_effect_number(protection_effect_number-1)
                else:    
                    chain_row.set_main_protection(selected_card)
                    chain_row.get_main_protection().get_ability().get_protection().set_protection_effect_number(1)
                    if chain_row.get_mpei_graduate() is not None:
                        chain_row.get_main_protection().get_ability().get_protection().set_is_immune_due_to_mpei_graduate(True)
            update_primary_object_protection_number(chain, chain_row, selected_card, selected_slot_index)
        elif selected_slot_index == 2:  # Первичный объект
            if (is_attack_phase and 
            ((chain_row.get_primary_object().get_primary_object().get_mf_protection_number() <= 0 and selected_card.get_short_circuit().get_short_circuit_type() == ShortCircuitType.MF) or
            (chain_row.get_primary_object().get_primary_object().get_ground_protection_number() <= 0 and selected_card.get_short_circuit().get_short_circuit_type() == ShortCircuitType.GROUND))):
                if chain_row.get_primary_object().get_primary_object().is_special_primary_object_type:
                    game.players[game.current_player_idx].score += 2
                else:
                    game.players[game.current_player_idx].score += 1

                if chain_row.get_primary_object().get_primary_object().get_primary_object_type() == PrimaryObjectType.STATION:
                    if (chain_row.get_backup_protection() is not None and 
                    chain.get_substation_row().get_primary_object() is not None and
                    chain_row.get_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_MF):
                        protection_effect_number_to_delete = chain_row.get_backup_protection().get_ability().get_protection().get_protection_effect_number()
                        protection_effect_number = chain.get_substation_row().get_primary_object().get_primary_object().get_mf_protection_number()
                        chain.get_substation_row().get_primary_object().get_primary_object().set_mf_protection_number(protection_effect_number - protection_effect_number_to_delete)
                    if (chain_row.get_backup_protection() is not None and 
                    chain.get_substation_row().get_primary_object() is not None and
                    chain_row.get_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_GROUND):
                        protection_effect_number_to_delete = chain_row.get_backup_protection().get_ability().get_protection().get_protection_effect_number()
                        protection_effect_number = chain.get_substation_row().get_primary_object().get_primary_object().get_ground_protection_number()
                        chain.get_substation_row().get_primary_object().get_primary_object().set_ground_protection_number(protection_effect_number - protection_effect_number_to_delete)
                    if (chain_row.get_second_backup_protection() is not None and 
                    chain.get_substation_row().get_primary_object() is not None and
                    chain_row.get_second_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_MF):
                        protection_effect_number_to_delete = chain_row.get_second_backup_protection().get_ability().get_protection().get_protection_effect_number()
                        protection_effect_number = chain.get_substation_row().get_primary_object().get_primary_object().get_mf_protection_number()
                        chain.get_substation_row().get_primary_object().get_primary_object().set_mf_protection_number(protection_effect_number - protection_effect_number_to_delete)
                    if (chain_row.get_second_backup_protection() is not None and 
                    chain.get_substation_row().get_primary_object() is not None and
                    chain_row.get_second_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_GROUND):
                        protection_effect_number_to_delete = chain_row.get_second_backup_protection().get_ability().get_protection().get_protection_effect_number()
                        protection_effect_number = chain.get_substation_row().get_primary_object().get_primary_object().get_ground_protection_number()
                        chain.get_substation_row().get_primary_object().get_primary_object().set_ground_protection_number(protection_effect_number - protection_effect_number_to_delete)
                
                if chain_row.get_primary_object().get_primary_object().get_primary_object_type() == PrimaryObjectType.SUBSTATION:
                    if (chain_row.get_backup_protection() is not None and 
                    chain.get_load_row().get_primary_object() is not None and
                    chain_row.get_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_MF):
                        protection_effect_number_to_delete = chain_row.get_backup_protection().get_ability().get_protection().get_protection_effect_number()
                        protection_effect_number = chain.get_load_row().get_primary_object().get_primary_object().get_mf_protection_number()
                        chain.get_load_row().get_primary_object().get_primary_object().set_mf_protection_number(protection_effect_number - protection_effect_number_to_delete)
                    if (chain_row.get_backup_protection() is not None and 
                    chain.get_load_row().get_primary_object() is not None and
                    chain_row.get_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_GROUND):
                        protection_effect_number_to_delete = chain_row.get_backup_protection().get_ability().get_protection().get_protection_effect_number()
                        protection_effect_number = chain.get_load_row().get_primary_object().get_primary_object().get_ground_protection_number()
                        chain.get_load_row().get_primary_object().get_primary_object().set_ground_protection_number(protection_effect_number - protection_effect_number_to_delete)
                    if (chain_row.get_second_backup_protection() is not None and 
                    chain.get_load_row().get_primary_object() is not None and
                    chain_row.get_second_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_MF):
                        protection_effect_number_to_delete = chain_row.get_second_backup_protection().get_ability().get_protection().get_protection_effect_number()
                        protection_effect_number = chain.get_load_row().get_primary_object().get_primary_object().get_mf_protection_number()
                        chain.get_load_row().get_primary_object().get_primary_object().set_mf_protection_number(protection_effect_number - protection_effect_number_to_delete)
                    if (chain_row.get_second_backup_protection() is not None and 
                    chain.get_load_row().get_primary_object() is not None and
                    chain_row.get_second_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_GROUND):
                        protection_effect_number_to_delete = chain_row.get_second_backup_protection().get_ability().get_protection().get_protection_effect_number()
                        protection_effect_number = chain.get_load_row().get_primary_object().get_primary_object().get_ground_protection_number()
                        chain.get_load_row().get_primary_object().get_primary_object().set_ground_protection_number(protection_effect_number - protection_effect_number_to_delete)
                chain_row.set_primary_object(None)
                chain_row.set_mpei_graduate(None)
                chain_row.set_main_protection(None)
                chain_row.set_backup_protection(None)
                chain_row.set_second_backup_protection(None)
                
            else:
                chain_row.set_primary_object(selected_card)

                refresh_protection_effect_numbers(chain)
        elif selected_slot_index == 3:  # Резервная защита
            if selected_card.get_ability().get_protection() is not None:
                if (is_attack_phase and 
                not chain_row.get_backup_protection().get_ability().get_protection().get_is_immune_due_to_mpei_graduate() and 
                chain_row.get_backup_protection().get_ability().get_protection().get_protection_effect_number() > 0):
                    protection_effect_number = chain_row.get_backup_protection().get_ability().get_protection().get_protection_effect_number()
                    chain_row.get_backup_protection().get_ability().get_protection().set_protection_effect_number(protection_effect_number-1)
                else:
                    chain_row.set_backup_protection(selected_card)
                    chain_row.get_backup_protection().get_ability().get_protection().set_protection_effect_number(1)
                    if chain_row.get_mpei_graduate() is not None:
                        chain_row.get_backup_protection().get_ability().get_protection().set_is_immune_due_to_mpei_graduate(True)
            update_primary_object_protection_number(chain, chain_row, selected_card, selected_slot_index)
        elif selected_slot_index == 4:  # Вторая резервная
            if selected_card.get_ability().get_protection() is not None:
                if (is_attack_phase and 
                not chain_row.set_second_backup_protection().get_ability().get_protection().get_is_immune_due_to_mpei_graduate() and 
                chain_row.set_second_backup_protection().get_ability().get_protection().get_protection_effect_number() > 0):
                    protection_effect_number = chain_row.set_second_backup_protection().get_ability().get_protection().get_protection_effect_number()
                    chain_row.set_second_backup_protection().get_ability().get_protection().set_protection_effect_number(protection_effect_number-1)
                else:
                    chain_row.set_second_backup_protection(selected_card)
                    chain_row.get_second_backup_protection().get_ability().get_protection().set_protection_effect_number(1)
                    if chain_row.get_mpei_graduate() is not None:
                        chain_row.get_second_backup_protection().get_ability().get_protection().set_is_immune_due_to_mpei_graduate(True)
            update_primary_object_protection_number(chain, chain_row, selected_card, selected_slot_index)

        game.players[0].hand.pop(selected_card_index)
        updated_hand = game.players[0].hand
        player_hand = []
        player_hand.extend(updated_hand)

        selected_card_index = -1
        hovered_card_index = -1
        previous_hovered_index = -1

        renpy.hide("zoomed_chain")
        renpy.restart_interaction()

    def update_primary_object_protection_number(chain, chain_row, selected_card, selected_slot_index):
        if chain_row.get_primary_object().get_primary_object().get_primary_object_type() == PrimaryObjectType.STATION:
            if selected_slot_index != 2: 
                if selected_card.get_ability().get_special_action() is not None:
                    if selected_card.get_ability().get_special_action().get_special_ability_type() == SpecialAbilityType.DOUBLE_SET:
                        if selected_slot_index == 1 and not chain_row.get_main_protection().get_ability().get_protection().get_is_doubled(): 
                            chain_row.get_main_protection().get_ability().get_protection().set_is_doubled(True, selected_card)
                            protection_effect_number = chain_row.get_main_protection().get_ability().get_protection().get_protection_effect_number()
                            chain_row.get_main_protection().get_ability().get_protection().set_protection_effect_number(protection_effect_number + 1)
                            chain_row.get_primary_object().get_primary_object().add_mf_protection()
                            chain_row.get_primary_object().get_primary_object().add_ground_protection()
                        if selected_slot_index == 3 and not chain_row.get_backup_protection().get_ability().get_protection().get_is_doubled(): 
                            chain_row.get_backup_protection().get_ability().get_protection().set_is_doubled(True, selected_card)
                            protection_effect_number = chain_row.get_backup_protection().get_ability().get_protection().get_protection_effect_number()
                            chain_row.get_backup_protection().get_ability().get_protection().set_protection_effect_number(protection_effect_number + 1)
                            if chain_row.get_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_GROUND:
                                chain_row.get_primary_object().get_primary_object().add_ground_protection()
                                if chain.get_substation_row().get_primary_object() is not None:
                                    chain.get_substation_row().get_primary_object().get_primary_object().add_ground_protection()
                            elif chain_row.get_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_MF:
                                chain_row.get_primary_object().get_primary_object().add_mf_protection()
                                if chain.get_substation_row().get_primary_object() is not None:
                                    chain.get_substation_row().get_primary_object().get_primary_object().add_mf_protection()
                            elif chain_row.get_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.RZA_PROTECTION:
                                chain_row.get_primary_object().get_primary_object().add_mf_protection()
                                chain_row.get_primary_object().get_primary_object().add_ground_protection()
                                if chain.get_substation_row().get_primary_object() is not None:
                                    chain.get_substation_row().get_primary_object().get_primary_object().add_ground_protection()
                                    chain.get_substation_row().get_primary_object().get_primary_object().add_mf_protection()
                        if selected_slot_index == 4 and not chain_row.get_second_backup_protection().get_ability().get_protection().get_is_doubled(): 
                            chain_row.get_second_backup_protection().get_ability().get_protection().set_is_doubled(True, selected_card)
                            protection_effect_number = chain_row.get_second_backup_protection().get_ability().get_protection().get_protection_effect_number()
                            chain_row.get_second_backup_protection().get_ability().get_protection().set_protection_effect_number(protection_effect_number + 1)
                            if chain_row.get_second_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_GROUND:
                                chain_row.get_primary_object().get_primary_object().add_ground_protection()
                                if chain.get_substation_row().get_primary_object() is not None:
                                    chain.get_substation_row().get_primary_object().get_primary_object().add_ground_protection()
                            elif chain_row.get_second_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_MF:
                                chain_row.get_primary_object().get_primary_object().add_mf_protection()
                                if chain.get_substation_row().get_primary_object() is not None:
                                    chain.get_substation_row().get_primary_object().get_primary_object().add_mf_protection()
                            elif chain_row.get_second_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.RZA_PROTECTION:
                                chain_row.get_primary_object().get_primary_object().add_mf_protection()
                                chain_row.get_primary_object().get_primary_object().add_ground_protection()
                                if chain.get_substation_row().get_primary_object() is not None:
                                    chain.get_substation_row().get_primary_object().get_primary_object().add_ground_protection()
                                    chain.get_substation_row().get_primary_object().get_primary_object().add_mf_protection()
            

                    if selected_card.get_ability().get_special_action().get_special_ability_type() == SpecialAbilityType.SETTING_ERROR:
                        if selected_slot_index == 1: 
                            protection_effect_number = chain_row.get_main_protection().get_ability().get_protection().get_protection_effect_number()
                            chain_row.get_main_protection().get_ability().get_protection().set_protection_effect_number(protection_effect_number - 1)
                            chain_row.get_primary_object().get_primary_object().remove_mf_protection()
                            chain_row.get_primary_object().get_primary_object().remove_ground_protection()
                        if selected_slot_index == 3: 
                            protection_effect_number = chain_row.get_backup_protection().get_ability().get_protection().get_protection_effect_number()
                            chain_row.get_backup_protection().get_ability().get_protection().set_protection_effect_number(protection_effect_number - 1)
                            if chain_row.get_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_GROUND:
                                chain_row.get_primary_object().get_primary_object().remove_ground_protection()
                                if chain.get_substation_row().get_primary_object() is not None:
                                    chain.get_substation_row().get_primary_object().get_primary_object().remove_ground_protection()
                            elif chain_row.get_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_MF:
                                chain_row.get_primary_object().get_primary_object().remove_mf_protection()
                                if chain.get_substation_row().get_primary_object() is not None:
                                    chain.get_substation_row().get_primary_object().get_primary_object().remove_mf_protection()
                            elif chain_row.get_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.RZA_PROTECTION:
                                chain_row.get_primary_object().get_primary_object().remove_mf_protection()
                                chain_row.get_primary_object().get_primary_object().remove_ground_protection()
                                if chain.get_substation_row().get_primary_object() is not None:
                                    chain.get_substation_row().get_primary_object().get_primary_object().remove_ground_protection()
                                    chain.get_substation_row().get_primary_object().get_primary_object().remove_mf_protection()
                        if selected_slot_index == 4: 
                            protection_effect_number = chain_row.get_second_backup_protection().get_ability().get_protection().get_protection_effect_number()
                            chain_row.get_second_backup_protection().get_ability().get_protection().set_protection_effect_number(protection_effect_number - 1)
                            if chain_row.get_second_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_GROUND:
                                chain_row.get_primary_object().get_primary_object().remove_ground_protection()
                                if chain.get_substation_row().get_primary_object() is not None:
                                    chain.get_substation_row().get_primary_object().get_primary_object().remove_ground_protection()
                            elif chain_row.get_second_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_MF:
                                chain_row.get_primary_object().get_primary_object().remove_mf_protection()
                                if chain.get_substation_row().get_primary_object() is not None:
                                    chain.get_substation_row().get_primary_object().get_primary_object().remove_mf_protection()
                            elif chain_row.get_second_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.RZA_PROTECTION:
                                chain_row.get_primary_object().get_primary_object().remove_mf_protection()
                                chain_row.get_primary_object().get_primary_object().remove_ground_protection()
                                if chain.get_substation_row().get_primary_object() is not None:
                                    chain.get_substation_row().get_primary_object().get_primary_object().remove_ground_protection()
                                    chain.get_substation_row().get_primary_object().get_primary_object().remove_mf_protection()


                    if selected_card.get_ability().get_special_action().get_special_ability_type() == SpecialAbilityType.CYBER_ATTACK:
                        chain_row.get_primary_object().get_primary_object().reset_mf_protection()
                        chain_row.get_primary_object().get_primary_object().reset_ground_protection()
                        # if chain_row.get_main_protection() is not None:
                        #     chain_row.get_main_protection().get_ability().get_protection().set_protection_effect_number(0)
                        # if chain_row.get_backup_protection() is not None:
                        #     chain_row.get_backup_protection().get_ability().get_protection().set_protection_effect_number(0)
                        # if chain_row.get_second_backup_protection() is not None:
                        #     chain_row.get_second_backup_protection().get_ability().get_protection().set_protection_effect_number(0)
                        # if chain.get_substation_row().get_primary_object() is not None:
                        if (chain_row.get_main_protection() is not None and 
                        (chain_row.get_main_protection().get_ability().get_protection().get_protection_type() == ProtectionType.MAIN or chain_row.get_main_protection().get_ability().get_protection().get_protection_type() == ProtectionType.RZA_PROTECTION)):
                            while chain_row.get_main_protection().get_ability().get_protection().get_protection_effect_number() > 0:
                                chain_row.get_primary_object().get_primary_object().remove_ground_protection()
                                chain_row.get_primary_object().get_primary_object().remove_mf_protection()
                                protection_effect_number = chain_row.get_main_protection().get_ability().get_protection().get_protection_effect_number()
                                chain_row.get_main_protection().get_ability().get_protection().set_protection_effect_number(protection_effect_number - 1)
                        if chain_row.get_backup_protection() is not None and chain_row.get_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_GROUND:
                            while chain_row.get_backup_protection().get_ability().get_protection().get_protection_effect_number() > 0:
                                if chain.get_substation_row().get_primary_object() is not None:
                                    chain.get_substation_row().get_primary_object().get_primary_object().remove_ground_protection()
                                protection_effect_number = chain_row.get_backup_protection().get_ability().get_protection().get_protection_effect_number()
                                chain_row.get_backup_protection().get_ability().get_protection().set_protection_effect_number(protection_effect_number - 1)
                        if chain_row.get_backup_protection() is not None and chain_row.get_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_MF:
                            while chain_row.get_backup_protection().get_ability().get_protection().get_protection_effect_number() > 0:
                                if chain.get_substation_row().get_primary_object() is not None:
                                    chain.get_substation_row().get_primary_object().get_primary_object().remove_mf_protection()
                                protection_effect_number = chain_row.get_backup_protection().get_ability().get_protection().get_protection_effect_number()
                                chain_row.get_backup_protection().get_ability().get_protection().set_protection_effect_number(protection_effect_number - 1)
                        if chain_row.get_backup_protection() is not None and chain_row.get_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.RZA_PROTECTION:
                            while chain_row.get_backup_protection().get_ability().get_protection().get_protection_effect_number() > 0:
                                if chain.get_substation_row().get_primary_object() is not None:
                                    chain.get_substation_row().get_primary_object().get_primary_object().remove_mf_protection()
                                    chain.get_substation_row().get_primary_object().get_primary_object().remove_ground_protection()
                                protection_effect_number = chain_row.get_backup_protection().get_ability().get_protection().get_protection_effect_number()
                                chain_row.get_backup_protection().get_ability().get_protection().set_protection_effect_number(protection_effect_number - 1)
                        if chain_row.get_second_backup_protection() is not None and chain_row.get_second_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_GROUND:
                            while chain_row.get_second_backup_protection().get_ability().get_protection().get_protection_effect_number() > 0:
                                if chain.get_substation_row().get_primary_object() is not None:
                                    chain.get_substation_row().get_primary_object().get_primary_object().remove_ground_protection()
                                protection_effect_number = chain_row.get_second_backup_protection().get_ability().get_protection().get_protection_effect_number()
                                chain_row.get_second_backup_protection().get_ability().get_protection().set_protection_effect_number(protection_effect_number - 1)
                        if chain_row.get_second_backup_protection() is not None and chain_row.get_second_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_MF:
                            while chain_row.get_second_backup_protection().get_ability().get_protection().get_protection_effect_number() > 0:
                                if chain.get_substation_row().get_primary_object() is not None:
                                    chain.get_substation_row().get_primary_object().get_primary_object().remove_mf_protection()
                                protection_effect_number = chain_row.get_second_backup_protection().get_ability().get_protection().get_protection_effect_number()
                                chain_row.get_second_backup_protection().get_ability().get_protection().set_protection_effect_number(protection_effect_number - 1)
                        if chain_row.get_second_backup_protection() is not None and chain_row.get_second_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.RZA_PROTECTION:
                            while chain_row.get_second_backup_protection().get_ability().get_protection().get_protection_effect_number() > 0:
                                if chain.get_substation_row().get_primary_object() is not None:
                                    chain.get_substation_row().get_primary_object().get_primary_object().remove_mf_protection()
                                    chain.get_substation_row().get_primary_object().get_primary_object().remove_ground_protection()
                                protection_effect_number = chain_row.get_second_backup_protection().get_ability().get_protection().get_protection_effect_number()
                                chain_row.get_second_backup_protection().get_ability().get_protection().set_protection_effect_number(protection_effect_number - 1)
                                  

                elif (selected_card.get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_GROUND):
                    chain_row.get_primary_object().get_primary_object().add_ground_protection()
                    if chain.get_substation_row().get_primary_object() is not None:
                        chain.get_substation_row().get_primary_object().get_primary_object().add_ground_protection()
                elif (selected_card.get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_MF):
                    chain_row.get_primary_object().get_primary_object().add_mf_protection()
                    if chain.get_substation_row().get_primary_object() is not None:
                        chain.get_substation_row().get_primary_object().get_primary_object().add_mf_protection()
                elif (selected_card.get_ability().get_protection().get_protection_type() == ProtectionType.MAIN or
                    (selected_slot_index == 1 and selected_card.get_ability().get_protection().get_protection_type() == ProtectionType.RZA_PROTECTION)):
                    chain_row.get_primary_object().get_primary_object().add_mf_protection()
                    chain_row.get_primary_object().get_primary_object().add_ground_protection()
                elif (selected_slot_index != 1 and selected_card.get_ability().get_protection().get_protection_type() == ProtectionType.RZA_PROTECTION):
                    chain_row.get_primary_object().get_primary_object().add_mf_protection()
                    chain_row.get_primary_object().get_primary_object().add_ground_protection()
                    if chain.get_substation_row().get_primary_object() is not None:
                        chain.get_substation_row().get_primary_object().get_primary_object().add_ground_protection()
                        chain.get_substation_row().get_primary_object().get_primary_object().add_mf_protection()

        if chain_row.get_primary_object().get_primary_object().get_primary_object_type() == PrimaryObjectType.SUBSTATION:
            if selected_slot_index == 2:
                if chain.get_station_row().get_backup_protection() is not None:
                    if chain.get_station_row().get_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_GROUND:
                        chain_row.get_primary_object().get_primary_object().add_ground_protection()
                    elif chain.get_station_row().get_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_MF:
                        chain_row.get_primary_object().get_primary_object().add_mf_protection()
                    elif chain.get_station_row().get_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.RZA_PROTECTION:
                        chain_row.get_primary_object().get_primary_object().add_mf_protection()
                        chain_row.get_primary_object().get_primary_object().add_ground_protection()

                if chain.get_station_row().get_second_backup_protection() is not None: 
                    if chain.get_station_row().get_second_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_GROUND:
                        chain_row.get_primary_object().get_primary_object().add_ground_protection()
                    elif chain.get_station_row().get_second_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_MF:
                        chain_row.get_primary_object().get_primary_object().add_mf_protection()
                    elif chain.get_station_row().get_second_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.RZA_PROTECTION:
                        chain_row.get_primary_object().get_primary_object().add_mf_protection()
                        chain_row.get_primary_object().get_primary_object().add_ground_protection()
                
            
            elif selected_card.get_ability().get_special_action() is not None:
                if selected_card.get_ability().get_special_action().get_special_ability_type() == SpecialAbilityType.DOUBLE_SET:
                    if selected_slot_index == 1: 
                        chain_row.get_main_protection().get_ability().get_protection().set_is_doubled(True, selected_card)
                        protection_effect_number = chain_row.get_main_protection().get_ability().get_protection().get_protection_effect_number()
                        chain_row.get_main_protection().get_ability().get_protection().set_protection_effect_number(protection_effect_number + 1)
                        chain_row.get_primary_object().get_primary_object().add_mf_protection()
                        chain_row.get_primary_object().get_primary_object().add_ground_protection()
                    if selected_slot_index == 3: 
                        chain_row.get_backup_protection().get_ability().get_protection().set_is_doubled(True, selected_card)
                        protection_effect_number = chain_row.get_backup_protection().get_ability().get_protection().get_protection_effect_number()
                        chain_row.get_backup_protection().get_ability().get_protection().set_protection_effect_number(protection_effect_number + 1)
                        if chain_row.get_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_GROUND:
                            chain_row.get_primary_object().get_primary_object().add_ground_protection()
                            if chain.get_load_row().get_primary_object() is not None:
                                chain.get_load_row().get_primary_object().get_primary_object().add_ground_protection()
                        elif chain_row.get_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_MF:
                            chain_row.get_primary_object().get_primary_object().add_mf_protection()
                            if chain.get_load_row().get_primary_object() is not None:
                                chain.get_load_row().get_primary_object().get_primary_object().add_mf_protection()
                        elif chain_row.get_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.RZA_PROTECTION:
                            chain_row.get_primary_object().get_primary_object().add_mf_protection()
                            chain_row.get_primary_object().get_primary_object().add_ground_protection()
                            if chain.get_load_row().get_primary_object() is not None:
                                chain.get_load_row().get_primary_object().get_primary_object().add_ground_protection()
                                chain.get_load_row().get_primary_object().get_primary_object().add_mf_protection()
                    if selected_slot_index == 4: 
                        chain_row.get_second_backup_protection().get_ability().get_protection().set_is_doubled(True, selected_card)
                        protection_effect_number = chain_row.get_second_backup_protection().get_ability().get_protection().get_protection_effect_number()
                        chain_row.get_second_backup_protection().get_ability().get_protection().set_protection_effect_number(protection_effect_number + 1)
                        if chain_row.get_second_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_GROUND:
                            chain_row.get_primary_object().get_primary_object().add_ground_protection()
                            if chain.get_load_row().get_primary_object() is not None:
                                chain.get_load_row().get_primary_object().get_primary_object().add_ground_protection()
                        elif chain_row.get_second_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_MF:
                            chain_row.get_primary_object().get_primary_object().add_mf_protection()
                            if chain.get_load_row().get_primary_object() is not None:
                                chain.get_load_row().get_primary_object().get_primary_object().add_mf_protection()
                        elif chain_row.get_second_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.RZA_PROTECTION:
                            chain_row.get_primary_object().get_primary_object().add_mf_protection()
                            chain_row.get_primary_object().get_primary_object().add_ground_protection()
                            if chain.get_load_row().get_primary_object() is not None:
                                chain.get_load_row().get_primary_object().get_primary_object().add_ground_protection()
                                chain.get_load_row().get_primary_object().get_primary_object().add_mf_protection()



                elif selected_card.get_ability().get_special_action().get_special_ability_type() == SpecialAbilityType.SETTING_ERROR:
                    if selected_slot_index == 1: 
                        protection_effect_number = chain_row.get_main_protection().get_ability().get_protection().get_protection_effect_number()
                        chain_row.get_main_protection().get_ability().get_protection().set_protection_effect_number(protection_effect_number - 1)
                        chain_row.get_primary_object().get_primary_object().remove_mf_protection()
                        chain_row.get_primary_object().get_primary_object().remove_ground_protection()
                    if selected_slot_index == 3: 
                        protection_effect_number = chain_row.get_backup_protection().get_ability().get_protection().get_protection_effect_number()
                        chain_row.get_backup_protection().get_ability().get_protection().set_protection_effect_number(protection_effect_number - 1)
                        if chain_row.get_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_GROUND:
                            chain_row.get_primary_object().get_primary_object().remove_ground_protection()
                            if chain.get_load_row().get_primary_object() is not None:
                                chain.get_load_row().get_primary_object().get_primary_object().remove_ground_protection()
                        elif chain_row.get_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_MF:
                            chain_row.get_primary_object().get_primary_object().remove_mf_protection()
                            if chain.get_load_row().get_primary_object() is not None:
                                chain.get_load_row().get_primary_object().get_primary_object().remove_mf_protection()
                        elif chain_row.get_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.RZA_PROTECTION:
                            chain_row.get_primary_object().get_primary_object().remove_mf_protection()
                            chain_row.get_primary_object().get_primary_object().remove_ground_protection()
                            if chain.get_load_row().get_primary_object() is not None:
                                chain.get_load_row().get_primary_object().get_primary_object().remove_ground_protection()
                                chain.get_load_row().get_primary_object().get_primary_object().remove_mf_protection()
                    if selected_slot_index == 4: 
                        protection_effect_number = chain_row.get_second_backup_protection().get_ability().get_protection().get_protection_effect_number()
                        chain_row.get_second_backup_protection().get_ability().get_protection().set_protection_effect_number(protection_effect_number - 1)
                        if chain_row.get_second_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_GROUND:
                            chain_row.get_primary_object().get_primary_object().remove_ground_protection()
                            if chain.get_load_row().get_primary_object() is not None:
                                chain.get_load_row().get_primary_object().get_primary_object().remove_ground_protection()
                        elif chain_row.get_second_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_MF:
                            chain_row.get_primary_object().get_primary_object().remove_mf_protection()
                            if chain.get_load_row().get_primary_object() is not None:
                                chain.get_load_row().get_primary_object().get_primary_object().remove_mf_protection()
                        elif chain_row.get_second_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.RZA_PROTECTION:
                            chain_row.get_primary_object().get_primary_object().remove_mf_protection()
                            chain_row.get_primary_object().get_primary_object().remove_ground_protection()
                            if chain.get_load_row().get_primary_object() is not None:
                                chain.get_load_row().get_primary_object().get_primary_object().remove_ground_protection()
                                chain.get_load_row().get_primary_object().get_primary_object().remove_mf_protection()


                elif selected_card.get_ability().get_special_action().get_special_ability_type() == SpecialAbilityType.CYBER_ATTACK:
                    if (chain_row.get_main_protection() is not None and 
                    (chain_row.get_main_protection().get_ability().get_protection().get_protection_type() == ProtectionType.MAIN or chain_row.get_main_protection().get_ability().get_protection().get_protection_type() == ProtectionType.RZA_PROTECTION)):
                        while chain_row.get_main_protection().get_ability().get_protection().get_protection_effect_number() > 0:
                            chain_row.get_primary_object().get_primary_object().remove_ground_protection()
                            chain_row.get_primary_object().get_primary_object().remove_mf_protection()
                            protection_effect_number = chain_row.get_main_protection().get_ability().get_protection().get_protection_effect_number()
                            chain_row.get_main_protection().get_ability().get_protection().set_protection_effect_number(protection_effect_number - 1)
                    if chain_row.get_backup_protection() is not None and chain_row.get_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_GROUND:
                        while chain_row.get_backup_protection().get_ability().get_protection().get_protection_effect_number() > 0:
                            if chain.get_load_row().get_primary_object() is not None:
                                chain.get_load_row().get_primary_object().get_primary_object().remove_ground_protection()
                            chain_row.get_primary_object().get_primary_object().remove_ground_protection()
                            protection_effect_number = chain_row.get_backup_protection().get_ability().get_protection().get_protection_effect_number()
                            chain_row.get_backup_protection().get_ability().get_protection().set_protection_effect_number(protection_effect_number - 1)
                    if chain_row.get_backup_protection() is not None and chain_row.get_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_MF:
                        while chain_row.get_backup_protection().get_ability().get_protection().get_protection_effect_number() > 0:
                            if chain.get_load_row().get_primary_object() is not None:
                                chain.get_load_row().get_primary_object().get_primary_object().remove_mf_protection()
                            chain_row.get_primary_object().get_primary_object().remove_mf_protection()
                            protection_effect_number = chain_row.get_backup_protection().get_ability().get_protection().get_protection_effect_number()
                            chain_row.get_backup_protection().get_ability().get_protection().set_protection_effect_number(protection_effect_number - 1)
                    if chain_row.get_backup_protection() is not None and chain_row.get_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.RZA_PROTECTION:
                        while chain_row.get_backup_protection().get_ability().get_protection().get_protection_effect_number() > 0:
                            if chain.get_load_row().get_primary_object() is not None:
                                chain.get_load_row().get_primary_object().get_primary_object().remove_mf_protection()
                                chain.get_load_row().get_primary_object().get_primary_object().remove_ground_protection()
                            chain_row.get_primary_object().get_primary_object().remove_mf_protection()
                            chain_row.get_primary_object().get_primary_object().remove_ground_protection()
                            protection_effect_number = chain_row.get_backup_protection().get_ability().get_protection().get_protection_effect_number()
                            chain_row.get_backup_protection().get_ability().get_protection().set_protection_effect_number(protection_effect_number - 1)
                    if chain_row.get_second_backup_protection() is not None and chain_row.get_second_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_GROUND:
                        while chain_row.get_second_backup_protection().get_ability().get_protection().get_protection_effect_number() > 0:
                            if chain.get_load_row().get_primary_object() is not None:
                                chain.get_load_row().get_primary_object().get_primary_object().remove_ground_protection()
                            chain_row.get_primary_object().get_primary_object().remove_ground_protection()
                            protection_effect_number = chain_row.get_second_backup_protection().get_ability().get_protection().get_protection_effect_number()
                            chain_row.get_second_backup_protection().get_ability().get_protection().set_protection_effect_number(protection_effect_number - 1)
                    if chain_row.get_second_backup_protection() is not None and chain_row.get_second_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_MF:
                        while chain_row.get_second_backup_protection().get_ability().get_protection().get_protection_effect_number() > 0:
                            if chain.get_load_row().get_primary_object() is not None:
                                chain.get_load_row().get_primary_object().get_primary_object().remove_mf_protection()
                            chain_row.get_primary_object().get_primary_object().remove_mf_protection()
                            protection_effect_number = chain_row.get_second_backup_protection().get_ability().get_protection().get_protection_effect_number()
                            chain_row.get_second_backup_protection().get_ability().get_protection().set_protection_effect_number(protection_effect_number - 1)
                    if chain_row.get_second_backup_protection() is not None and chain_row.get_second_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.RZA_PROTECTION:
                        while chain_row.get_second_backup_protection().get_ability().get_protection().get_protection_effect_number() > 0:
                            if chain.get_load_row().get_primary_object() is not None:
                                chain.get_load_row().get_primary_object().get_primary_object().remove_mf_protection()
                                chain.get_load_row().get_primary_object().get_primary_object().remove_ground_protection()
                            chain_row.get_primary_object().get_primary_object().remove_mf_protection()
                            chain_row.get_primary_object().get_primary_object().remove_ground_protection()
                            protection_effect_number = chain_row.get_second_backup_protection().get_ability().get_protection().get_protection_effect_number()
                            chain_row.get_second_backup_protection().get_ability().get_protection().set_protection_effect_number(protection_effect_number - 1)


            
            
            elif (selected_card.get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_GROUND):
                chain_row.get_primary_object().get_primary_object().add_ground_protection()
                if chain.get_load_row().get_primary_object() is not None:
                    chain.get_load_row().get_primary_object().get_primary_object().add_ground_protection()
            elif (selected_card.get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_MF):
                chain_row.get_primary_object().get_primary_object().add_mf_protection()
                if chain.get_load_row().get_primary_object() is not None:
                    chain.get_load_row().get_primary_object().get_primary_object().add_mf_protection()
            elif (selected_card.get_ability().get_protection().get_protection_type() == ProtectionType.MAIN or
                (selected_slot_index == 1 and selected_card.get_ability().get_protection().get_protection_type() == ProtectionType.RZA_PROTECTION)):
                chain_row.get_primary_object().get_primary_object().add_mf_protection()
                chain_row.get_primary_object().get_primary_object().add_ground_protection()
            elif (selected_slot_index != 1 and selected_card.get_ability().get_protection().get_protection_type() == ProtectionType.RZA_PROTECTION):
                chain_row.get_primary_object().get_primary_object().add_mf_protection()
                chain_row.get_primary_object().get_primary_object().add_ground_protection()
                if chain.get_load_row().get_primary_object() is not None:
                    chain.get_load_row().get_primary_object().get_primary_object().add_ground_protection()
                    chain.get_load_row().get_primary_object().get_primary_object().add_mf_protection()
        if chain_row.get_primary_object().get_primary_object().get_primary_object_type() == PrimaryObjectType.LOAD:
            if selected_slot_index == 2:
                if chain.get_substation_row().get_backup_protection() is not None: 
                    if chain.get_substation_row().get_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_GROUND:
                        chain_row.get_primary_object().get_primary_object().add_ground_protection()
                    elif chain.get_substation_row().get_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_MF:
                        chain_row.get_primary_object().get_primary_object().add_mf_protection()
                    elif chain.get_substation_row().get_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.RZA_PROTECTION:
                        chain_row.get_primary_object().get_primary_object().add_mf_protection()
                        chain_row.get_primary_object().get_primary_object().add_ground_protection()

                if chain.get_substation_row().get_second_backup_protection() is not None: 
                    if chain.get_substation_row().get_second_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_GROUND:
                        chain_row.get_primary_object().get_primary_object().add_ground_protection()
                    elif chain.get_substation_row().get_second_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_MF:
                        chain_row.get_primary_object().get_primary_object().add_mf_protection()
                    elif chain.get_substation_row().get_second_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.RZA_PROTECTION:
                        chain_row.get_primary_object().get_primary_object().add_mf_protection()
                        chain_row.get_primary_object().get_primary_object().add_ground_protection()
            


            elif selected_card.get_ability().get_special_action() is not None:
                if selected_card.get_ability().get_special_action().get_special_ability_type() == SpecialAbilityType.DOUBLE_SET:
                    if selected_slot_index == 1: 
                        chain_row.get_main_protection().get_ability().get_protection().set_is_doubled(True, selected_card)
                        protection_effect_number = chain_row.get_main_protection().get_ability().get_protection().get_protection_effect_number()
                        chain_row.get_main_protection().get_ability().get_protection().set_protection_effect_number(protection_effect_number + 1)
                        chain_row.get_primary_object().get_primary_object().add_mf_protection()
                        chain_row.get_primary_object().get_primary_object().add_ground_protection()
                    if selected_slot_index == 3: 
                        chain_row.get_backup_protection().get_ability().get_protection().set_is_doubled(True, selected_card)
                        protection_effect_number = chain_row.get_backup_protection().get_ability().get_protection().get_protection_effect_number()
                        chain_row.get_backup_protection().get_ability().get_protection().set_protection_effect_number(protection_effect_number + 1)
                        if chain_row.get_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_GROUND:
                            chain_row.get_primary_object().get_primary_object().add_ground_protection()
                        elif chain_row.get_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_MF:
                            chain_row.get_primary_object().get_primary_object().add_mf_protection()
                        elif chain_row.get_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.RZA_PROTECTION:
                            chain_row.get_primary_object().get_primary_object().add_mf_protection()
                            chain_row.get_primary_object().get_primary_object().add_ground_protection()
                    if selected_slot_index == 4: 
                        chain_row.get_second_backup_protection().get_ability().get_protection().set_is_doubled(True, selected_card)
                        protection_effect_number = chain_row.get_second_backup_protection().get_ability().get_protection().get_protection_effect_number()
                        chain_row.get_second_backup_protection().get_ability().get_protection().set_protection_effect_number(protection_effect_number + 1)
                        if chain_row.get_second_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_GROUND:
                            chain_row.get_primary_object().get_primary_object().add_ground_protection()
                        elif chain_row.get_second_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_MF:
                            chain_row.get_primary_object().get_primary_object().add_mf_protection()
                        elif chain_row.get_second_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.RZA_PROTECTION:
                            chain_row.get_primary_object().get_primary_object().add_mf_protection()
                            chain_row.get_primary_object().get_primary_object().add_ground_protection()






                elif selected_card.get_ability().get_special_action().get_special_ability_type() == SpecialAbilityType.SETTING_ERROR:
                    if selected_slot_index == 1: 
                        protection_effect_number = chain_row.get_main_protection().get_ability().get_protection().get_protection_effect_number()
                        chain_row.get_main_protection().get_ability().get_protection().set_protection_effect_number(protection_effect_number - 1)
                        chain_row.get_primary_object().get_primary_object().remove_mf_protection()
                        chain_row.get_primary_object().get_primary_object().remove_ground_protection()
                    if selected_slot_index == 3: 
                        protection_effect_number = chain_row.get_backup_protection().get_ability().get_protection().get_protection_effect_number()
                        chain_row.get_backup_protection().get_ability().get_protection().set_protection_effect_number(protection_effect_number - 1)
                        if chain_row.get_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_GROUND:
                            chain_row.get_primary_object().get_primary_object().remove_ground_protection()
                        elif chain_row.get_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_MF:
                            chain_row.get_primary_object().get_primary_object().remove_mf_protection()
                        elif chain_row.get_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.RZA_PROTECTION:
                            chain_row.get_primary_object().get_primary_object().remove_mf_protection()
                            chain_row.get_primary_object().get_primary_object().remove_ground_protection()
                    if selected_slot_index == 4: 
                        protection_effect_number = chain_row.get_second_backup_protection().get_ability().get_protection().get_protection_effect_number()
                        chain_row.get_second_backup_protection().get_ability().get_protection().set_protection_effect_number(protection_effect_number - 1)
                        if chain_row.get_second_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_GROUND:
                            chain_row.get_primary_object().get_primary_object().remove_ground_protection()
                        elif chain_row.get_second_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_MF:
                            chain_row.get_primary_object().get_primary_object().remove_mf_protection()
                        elif chain_row.get_second_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.RZA_PROTECTION:
                            chain_row.get_primary_object().get_primary_object().remove_mf_protection()
                            chain_row.get_primary_object().get_primary_object().remove_ground_protection()


                elif selected_card.get_ability().get_special_action().get_special_ability_type() == SpecialAbilityType.CYBER_ATTACK:
                    if (chain_row.get_main_protection() is not None and 
                    (chain_row.get_main_protection().get_ability().get_protection().get_protection_type() == ProtectionType.MAIN or chain_row.get_main_protection().get_ability().get_protection().get_protection_type() == ProtectionType.RZA_PROTECTION)):
                        while chain_row.get_main_protection().get_ability().get_protection().get_protection_effect_number() > 0:
                            chain_row.get_primary_object().get_primary_object().remove_ground_protection()
                            chain_row.get_primary_object().get_primary_object().remove_mf_protection()
                            protection_effect_number = chain_row.get_main_protection().get_ability().get_protection().get_protection_effect_number()
                            chain_row.get_main_protection().get_ability().get_protection().set_protection_effect_number(protection_effect_number - 1)
                    if chain_row.get_backup_protection() is not None and chain_row.get_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_GROUND:
                        while chain_row.get_backup_protection().get_ability().get_protection().get_protection_effect_number() > 0:
                            chain_row.get_primary_object().get_primary_object().remove_ground_protection()
                            protection_effect_number = chain_row.get_backup_protection().get_ability().get_protection().get_protection_effect_number()
                            chain_row.get_backup_protection().get_ability().get_protection().set_protection_effect_number(protection_effect_number - 1)
                    if chain_row.get_backup_protection() is not None and chain_row.get_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_MF:
                        while chain_row.get_backup_protection().get_ability().get_protection().get_protection_effect_number() > 0:
                            chain_row.get_primary_object().get_primary_object().remove_mf_protection()
                            protection_effect_number = chain_row.get_backup_protection().get_ability().get_protection().get_protection_effect_number()
                            chain_row.get_backup_protection().get_ability().get_protection().set_protection_effect_number(protection_effect_number - 1)
                    if chain_row.get_backup_protection() is not None and chain_row.get_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.RZA_PROTECTION:
                        while chain_row.get_backup_protection().get_ability().get_protection().get_protection_effect_number() > 0:
                            chain_row.get_primary_object().get_primary_object().remove_mf_protection()
                            chain_row.get_primary_object().get_primary_object().remove_ground_protection()
                            protection_effect_number = chain_row.get_backup_protection().get_ability().get_protection().get_protection_effect_number()
                            chain_row.get_backup_protection().get_ability().get_protection().set_protection_effect_number(protection_effect_number - 1)
                    if chain_row.get_second_backup_protection() is not None and chain_row.get_second_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_GROUND:
                        while chain_row.get_second_backup_protection().get_ability().get_protection().get_protection_effect_number() > 0:
                            chain_row.get_primary_object().get_primary_object().remove_ground_protection()
                            protection_effect_number = chain_row.get_second_backup_protection().get_ability().get_protection().get_protection_effect_number()
                            chain_row.get_second_backup_protection().get_ability().get_protection().set_protection_effect_number(protection_effect_number - 1)
                    if chain_row.get_second_backup_protection() is not None and chain_row.get_second_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_MF:
                        while chain_row.get_second_backup_protection().get_ability().get_protection().get_protection_effect_number() > 0:
                            chain_row.get_primary_object().get_primary_object().remove_mf_protection()
                            protection_effect_number = chain_row.get_second_backup_protection().get_ability().get_protection().get_protection_effect_number()
                            chain_row.get_second_backup_protection().get_ability().get_protection().set_protection_effect_number(protection_effect_number - 1)
                    if chain_row.get_second_backup_protection() is not None and chain_row.get_second_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.RZA_PROTECTION:
                        while chain_row.get_second_backup_protection().get_ability().get_protection().get_protection_effect_number() > 0:
                            chain_row.get_primary_object().get_primary_object().remove_mf_protection()
                            chain_row.get_primary_object().get_primary_object().remove_ground_protection()
                            protection_effect_number = chain_row.get_second_backup_protection().get_ability().get_protection().get_protection_effect_number()
                            chain_row.get_second_backup_protection().get_ability().get_protection().set_protection_effect_number(protection_effect_number - 1)






            elif (selected_card.get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_GROUND):
                chain_row.get_primary_object().get_primary_object().add_ground_protection()
            elif (selected_card.get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_MF):
                chain_row.get_primary_object().get_primary_object().add_mf_protection()
            elif (selected_card.get_ability().get_protection().get_protection_type() == ProtectionType.MAIN or
                (selected_slot_index == 1 and selected_card.get_ability().get_protection().get_protection_type() == ProtectionType.RZA_PROTECTION)):
                chain_row.get_primary_object().get_primary_object().add_mf_protection()
                chain_row.get_primary_object().get_primary_object().add_ground_protection()
            elif (selected_slot_index != 1 and selected_card.get_ability().get_protection().get_protection_type() == ProtectionType.RZA_PROTECTION):
                chain_row.get_primary_object().get_primary_object().add_mf_protection()
                chain_row.get_primary_object().get_primary_object().add_ground_protection()

    def get_backcard_image(card):
        return f"blackout/Cards/backcard_{card.primary_object.type.value.lower()}.webp"

    def get_card_image(card):
        """Генерирует имя файла карты на основе комбинации всех enum"""
        
        parts = []
        
        # Добавляем имя на лицевой стороне
        parts.append(card.primary_object.name.replace(" ", "-"))

        # Добавляем primary object type, если имя на лицевой стороне не соответствует
        # названию primary object type
        if card.primary_object and card.primary_object.type and card.primary_object.name.replace(" ", "-") != card.primary_object.type.value.lower():
            primary_name = card.primary_object.type.value.lower()
            parts.append(primary_name.replace(" ", "-"))
        
        # Добавляем protection type
        if card.ability and card.ability.protection:
            protection_name = card.ability.protection.protection_type.value.lower()
            parts.append(protection_name.replace(" ", "-"))
        
        # Добавляем special action type
        if card.ability and card.ability.special_action:
            special_name = card.ability.special_action.special_ability_type.value.lower()
            parts.append(special_name.replace(" ", "-"))
        
        # Добавляем short circuit type
        if card.short_circuit:
            sc_name = card.short_circuit.short_circuit_type.value.lower()
            parts.append(sc_name.replace(" ", "-"))
                
        # Собираем имя файла
        filename = "_".join(parts) + ".webp"
        return f"blackout/Cards/{filename}"
    
    def update_player_hand(is_ai, is_card_adding):
        """Обновляет отображаемые карты игроков из объекта game"""
        global player_hand
        global ai_hand
        if game and game.players:
            if is_card_adding:
                if not is_ai:
                    human_player = next((player for player in game.players if not player.is_ai), None)
                    player_hand.append(human_player.hand[len(human_player.hand) - 1])
                else:
                    ai_player = next((player for player in game.players if player.is_ai), None)
                    if ai_player.hand[len(ai_player.hand) - 1] not in ai_hand:
                        ai_hand.append(ai_player.hand[len(ai_player.hand) - 1])
            else:
                if not is_ai:
                    player_hand.pop()
                else:
                    ai_hand.pop()
            renpy.restart_interaction()  # Принудительно обновляем интерфейс

    #------------------------------------------------------
    def ai_make_move_on_build_phase():
        global game, ai_hand
        
        ai_player = game.players[1]  # ИИ всегда второй игрок
        ai_hand = ai_player.hand
                
        played_card = False
        played_cards_number = 0
        
        player_cards_to_play_for_build_phase = 3 + sum(chain.is_complete() for chain in ai_player.chain)
        if sum(chain.is_complete() for chain in game.players[0].chain) > sum(chain.is_complete() for chain in ai_player.chain) and game.round > 2:
            player_cards_to_play_for_build_phase = 2

        # Попытка 1: Завершить неполные цепочки
        for chain in ai_player.chain:
            if (not chain.is_complete() and is_there_need_for_card_placement(chain)):
                # Проверить, какие слоты пусты и попытаться заполнить их
                while played_cards_number < player_cards_to_play_for_build_phase:
                    if chain.is_station_slot_free():
                        # Поиск карты станции в руке
                        station_card = find_card_by_type(ai_hand, PrimaryObjectType.STATION)
                        if station_card and chain.can_build_station(station_card):
                            play_ai_card(station_card, chain, "station")
                            played_cards_number = played_cards_number + 1
                            continue
                    
                    if chain.is_substation_slot_free():
                        # Поиск карты подстанции в руке
                        substation_card = find_card_by_type(ai_hand, PrimaryObjectType.SUBSTATION)
                        if substation_card and chain.can_build_substation(substation_card):
                            play_ai_card(substation_card, chain, "substation")
                            played_cards_number = played_cards_number + 1
                            continue
                    
                    if chain.is_load_slot_free():
                        # Поиск карты нагрузки в руке
                        load_card = find_card_by_type(ai_hand, PrimaryObjectType.LOAD)
                        if load_card and chain.can_build_load(load_card):
                            play_ai_card(load_card, chain, "load")
                            played_cards_number = played_cards_number + 1
                            continue
                    break
            if (chain.is_complete() and player_cards_to_play_for_build_phase != 2):
                played_cards_number = place_main_protections(chain, played_cards_number, player_cards_to_play_for_build_phase)
                played_cards_number = place_backup_protections(chain, played_cards_number, player_cards_to_play_for_build_phase)
                       
        # Попытка 2: Построить новую цепочку (найти полностью пустую цепочку)
        played_cards_number_for_chain_building = 0
        stop_iterationg = False
        for chain in ai_player.chain:
            if (not stop_iterationg and
                ((ai_player.empty_chain_round is not None and game.round - ai_player.empty_chain_round >= 1) or player_cards_to_play_for_build_phase != 2) and
                chain.is_station_slot_free() and 
                chain.is_substation_slot_free() and 
                chain.is_load_slot_free()):
                while played_cards_number_for_chain_building < 3:
                    station_card = find_card_by_type(ai_hand, PrimaryObjectType.STATION)
                    if station_card is not None and chain.can_build_station(station_card):
                        play_ai_card(station_card, chain, "station")
                        played_cards_number_for_chain_building += 1
                        continue
                    
                    substation_card = find_card_by_type(ai_hand, PrimaryObjectType.SUBSTATION)
                    if substation_card is not None and chain.can_build_substation(substation_card):
                        play_ai_card(substation_card, chain, "substation")
                        played_cards_number_for_chain_building += 1
                        continue

                    load_card = find_card_by_type(ai_hand, PrimaryObjectType.LOAD)
                    if load_card is not None and chain.can_build_load(load_card):
                        play_ai_card(load_card, chain, "load")
                        played_cards_number_for_chain_building += 1
                        continue
                    
                    stop_iterationg = True
                    break
                if (chain.is_complete() and player_cards_to_play_for_build_phase != 2):
                    played_cards_number = place_main_protections(chain, played_cards_number, player_cards_to_play_for_build_phase)
                    played_cards_number = place_backup_protections(chain, played_cards_number, player_cards_to_play_for_build_phase)
        
        # Попытка 5: Установить выпускника МЭИ для защиты от атак
        for chain in ai_player.chain:
            if (player_cards_to_play_for_build_phase != 2 and not (chain.get_incomplete_chain_round() is not None and (game.get_round() - chain.get_incomplete_chain_round()) >= 1)  
            and is_there_need_for_card_placement(chain)):
                while played_cards_number < player_cards_to_play_for_build_phase:
                    station_row = chain.get_station_row()
                    if (station_row.get_primary_object() is not None and 
                        station_row.get_mpei_graduate() is None and
                        (station_row.get_main_protection() is not None or 
                        station_row.get_backup_protection() is not None)):
                        
                        mpei_card = find_special_card(ai_hand, SpecialAbilityType.MPEI_GRADUATE)
                        if mpei_card and chain.can_use_mpei_graduate_for_station(mpei_card):
                            play_ai_card(mpei_card, chain, "mpei_station")
                            played_card = True
                            played_cards_number = played_cards_number + 1
                            continue
                    
                    substation_row = chain.get_substation_row()
                    if (
                        substation_row.get_primary_object() is not None and 
                        substation_row.get_mpei_graduate() is None and
                        (substation_row.get_main_protection() is not None or 
                        substation_row.get_backup_protection() is not None)):
                        
                        mpei_card = find_special_card(ai_hand, SpecialAbilityType.MPEI_GRADUATE)
                        if mpei_card and chain.can_use_mpei_graduate_for_substation(mpei_card):
                            play_ai_card(mpei_card, chain, "mpei_substation")
                            played_card = True
                            played_cards_number = played_cards_number + 1
                            continue  

                    load_row = chain.get_load_row()
                    if (
                        load_row.get_primary_object() is not None and 
                        load_row.get_mpei_graduatec() is None and
                        (load_row.get_main_protection() is not None or 
                        load_row.get_backup_protection() is not None)):
                        
                        mpei_card = find_special_card(ai_hand, SpecialAbilityType.MPEI_GRADUATE)
                        if mpei_card and chain.can_use_mpei_graduate_for_load(mpei_card):
                            play_ai_card(mpei_card, chain, "mpei_load")
                            played_card = True
                            played_cards_number = played_cards_number + 1
                            continue
                    break

        # Попытка 4: Установить вторые резервные защиты
        for chain in ai_player.chain:
            if (player_cards_to_play_for_build_phase != 2 and not (chain.get_incomplete_chain_round() is not None and (game.get_round() - chain.get_incomplete_chain_round()) >= 1)  
            and is_there_need_for_card_placement(chain)):
                while played_cards_number < player_cards_to_play_for_build_phase:
                    station_row = chain.get_station_row()
                    if (station_row.get_primary_object() is not None and 
                        station_row.get_second_backup_protection() is None):
                        
                        backup_protection_card = find_protection_card(ai_hand, [ProtectionType.BACKUP_MF, ProtectionType.BACKUP_GROUND, ProtectionType.RZA_PROTECTION])
                        if backup_protection_card and chain.can_build_second_backup_protection_for_station(backup_protection_card):
                            play_ai_card(backup_protection_card, chain, "second_backup_protection_station")
                            played_card = True
                            played_cards_number = played_cards_number + 1
                            continue
                    
                    substation_row = chain.get_substation_row()
                    if (
                        substation_row.get_primary_object() is not None and 
                        substation_row.get_second_backup_protection() is None):
                        
                        backup_protection_card = find_protection_card(ai_hand, [ProtectionType.BACKUP_MF, ProtectionType.BACKUP_GROUND, ProtectionType.RZA_PROTECTION])
                        if backup_protection_card and chain.can_build_second_backup_protection_for_substation(backup_protection_card):
                            play_ai_card(backup_protection_card, chain, "second_backup_protection_substation")
                            played_card = True
                            played_cards_number = played_cards_number + 1
                            continue
                    
                    load_row = chain.get_load_row()
                    if (
                        load_row.get_primary_object() is not None and 
                        load_row.get_second_backup_protection() is None):
                        
                        backup_protection_card = find_protection_card(ai_hand, [ProtectionType.BACKUP_MF, ProtectionType.BACKUP_GROUND, ProtectionType.RZA_PROTECTION])
                        if backup_protection_card and chain.can_build_second_backup_protection_for_load(backup_protection_card):
                            play_ai_card(backup_protection_card, chain, "second_backup_protection_load")
                            played_card = True
                            played_cards_number = played_cards_number + 1
                            continue
                    break

        card_removed = False
        if not card_removed and sum(chain.is_complete() for chain in ai_player.chain) == 0:
            station_cards_number = get_number_cards_by_type(ai_hand, PrimaryObjectType.STATION)
            substation_cards_number = get_number_cards_by_type(ai_hand, PrimaryObjectType.SUBSTATION)
            load_cards_number = get_number_cards_by_type(ai_hand, PrimaryObjectType.LOAD)
           
            if station_cards_number == 0:
                if substation_cards_number > load_cards_number:
                    play_ai_card(find_card_by_type(ai_hand, PrimaryObjectType.SUBSTATION), None, "remove_card")
                    card_removed = True
                else:
                    play_ai_card(find_card_by_type(ai_hand, PrimaryObjectType.LOAD), None, "remove_card")
                    card_removed = True
            elif substation_cards_number == 0:
                if station_cards_number > load_cards_number:
                    play_ai_card(find_card_by_type(ai_hand, PrimaryObjectType.STATION), None, "remove_card")
                    card_removed = True
                else:
                    play_ai_card(find_card_by_type(ai_hand, PrimaryObjectType.LOAD), None, "remove_card")
                    card_removed = True
            elif load_cards_number == 0:
                if station_cards_number > substation_cards_number:
                    play_ai_card(find_card_by_type(ai_hand, PrimaryObjectType.STATION), None, "remove_card")
                    card_removed = True
                else:
                    play_ai_card(find_card_by_type(ai_hand, PrimaryObjectType.SUBSTATION), None, "remove_card")
                    card_removed = True

        # Попытка 6: Усилить защиты двойным комплектом
        for chain in ai_player.chain:
            if (player_cards_to_play_for_build_phase != 2 and not (chain.get_incomplete_chain_round() is not None and (game.get_round() - chain.get_incomplete_chain_round()) >= 1)  
            and is_there_need_for_card_placement(chain)):
                while played_cards_number < player_cards_to_play_for_build_phase:
                    double_set_card = find_special_card(ai_hand, SpecialAbilityType.DOUBLE_SET)
                    if double_set_card and chain.can_use_double_set(double_set_card):

                        station_row = chain.get_station_row()
                        if (station_row.get_main_protection() is not None and 
                            not station_row.get_main_protection().get_ability().get_protection().get_is_doubled()):
                            play_ai_card(double_set_card, chain, "double_main_station")
                            played_card = True
                            played_cards_number = played_cards_number + 1
                            continue
                        
                        if (station_row.get_backup_protection() is not None and 
                            not station_row.get_backup_protection().get_ability().get_protection().get_is_doubled()):
                            play_ai_card(double_set_card, chain, "double_backup_station")
                            played_card = True
                            played_cards_number = played_cards_number + 1
                            continue

                        if (station_row.get_second_backup_protection() is not None and 
                            not station_row.get_second_backup_protection().get_ability().get_protection().get_is_doubled()):
                            play_ai_card(double_set_card, chain, "double_second_backup_station")
                            played_card = True
                            played_cards_number = played_cards_number + 1
                            continue

                        substation_row = chain.get_substation_row()
                        if (substation_row.get_main_protection() is not None and 
                            not substation_row.get_main_protection().get_ability().get_protection().get_is_doubled()):
                            play_ai_card(double_set_card, chain, "double_main_substation")
                            played_card = True
                            played_cards_number = played_cards_number + 1
                            continue
                        
                        if (substation_row.get_backup_protection() is not None and 
                            not substation_row.get_backup_protection().get_ability().get_protection().get_is_doubled()):
                            play_ai_card(double_set_card, chain, "double_backup_substation")
                            played_card = True
                            played_cards_number = played_cards_number + 1
                            continue

                        if (substation_row.get_second_backup_protection() is not None and 
                            not substation_row.get_second_backup_protection().get_ability().get_protection().get_is_doubled()):
                            play_ai_card(double_set_card, chain, "double_second_backup_substation")
                            played_card = True
                            played_cards_number = played_cards_number + 1
                            continue

                        load_row = chain.get_load_row()
                        if (load_row.get_main_protection() is not None and 
                            not load_row.get_main_protection().get_ability().get_protection().get_is_doubled()):
                            play_ai_card(double_set_card, chain, "double_main_load")
                            played_card = True
                            played_cards_number = played_cards_number + 1
                            continue
                        
                        if (load_row.get_backup_protection() is not None and 
                            not load_row.get_backup_protection().get_ability().get_protection().get_is_doubled()):
                            play_ai_card(double_set_card, chain, "double_backup_load")
                            played_card = True
                            played_cards_number = played_cards_number + 1
                            continue

                        if (load_row.get_second_backup_protection() is not None and 
                            not load_row.get_second_backup_protection().get_ability().get_protection().get_is_doubled()):
                            play_ai_card(double_set_card, chain, "double_second_backup_load")
                            played_card = True
                            played_cards_number = played_cards_number + 1
                            continue
                    break
                    
    def place_main_protections(chain, played_cards_number, player_cards_to_play_for_build_phase):
        global ai_hand
        if (not (chain.get_incomplete_chain_round() is not None and (game.get_round() - chain.get_incomplete_chain_round()) >= 1)):
            while played_cards_number < player_cards_to_play_for_build_phase:
                # Проверить станции
                station_row = chain.get_station_row()
                if (station_row.get_primary_object() is not None and 
                    station_row.get_main_protection() is None):
                    
                    # Поиск основной защиты
                    main_protection_card = find_protection_card(ai_hand, [ProtectionType.MAIN])
                    if main_protection_card and chain.can_build_main_protection_for_station(main_protection_card):
                        play_ai_card(main_protection_card, chain, "main_protection_station")
                        played_cards_number = played_cards_number + 1
                        continue
                
                # Проверить подстанции
                substation_row = chain.get_substation_row()
                if (
                    substation_row.get_primary_object() is not None and 
                    substation_row.get_main_protection() is None):
                    
                    main_protection_card = find_protection_card(ai_hand, [ProtectionType.MAIN])
                    if main_protection_card and chain.can_build_main_protection_for_substation(main_protection_card):
                        play_ai_card(main_protection_card, chain, "main_protection_substation")
                        played_cards_number = played_cards_number + 1
                        continue
                
                # Проверить нагрузки
                load_row = chain.get_load_row()
                if (
                    load_row.get_primary_object() is not None and 
                    load_row.get_main_protection() is None):
                    
                    main_protection_card = find_protection_card(ai_hand, [ProtectionType.MAIN])
                    if main_protection_card and chain.can_build_main_protection_for_load(main_protection_card):
                        play_ai_card(main_protection_card, chain, "main_protection_load")
                        played_cards_number = played_cards_number + 1
                        continue
                break
        return played_cards_number

    def place_backup_protections(chain, played_cards_number, player_cards_to_play_for_build_phase):   
        if (not (chain.get_incomplete_chain_round() is not None and (game.get_round() - chain.get_incomplete_chain_round()) >= 1)):
            while played_cards_number < player_cards_to_play_for_build_phase:
                station_row = chain.get_station_row()
                if (station_row.get_primary_object() is not None and 
                    station_row.get_backup_protection() is None):
                    
                    backup_protection_card = find_protection_card(ai_hand, [ProtectionType.BACKUP_MF, ProtectionType.BACKUP_GROUND, ProtectionType.RZA_PROTECTION])
                    if backup_protection_card and chain.can_build_backup_protection_for_station(backup_protection_card):
                        play_ai_card(backup_protection_card, chain, "backup_protection_station")
                        played_cards_number = played_cards_number + 1
                        continue
                
                substation_row = chain.get_substation_row()
                if (
                    substation_row.get_primary_object() is not None and 
                    substation_row.get_backup_protection() is None):
                    
                    backup_protection_card = find_protection_card(ai_hand, [ProtectionType.BACKUP_MF, ProtectionType.BACKUP_GROUND, ProtectionType.RZA_PROTECTION])
                    if backup_protection_card and chain.can_build_backup_protection_for_substation(backup_protection_card):
                        play_ai_card(backup_protection_card, chain, "backup_protection_substation")
                        played_cards_number = played_cards_number + 1
                        continue

                load_row = chain.get_load_row()
                if (
                    load_row.get_primary_object() is not None and 
                    load_row.get_second_backup_protection() is None):
                    
                    backup_protection_card = find_protection_card(ai_hand, [ProtectionType.BACKUP_MF, ProtectionType.BACKUP_GROUND, ProtectionType.RZA_PROTECTION])
                    if backup_protection_card and chain.can_build_backup_protection_for_load(backup_protection_card):
                        play_ai_card(backup_protection_card, chain, "backup_protection_load")
                        played_card = True
                        played_cards_number = played_cards_number + 1
                        continue
                break
        return played_cards_number

    def is_there_need_for_card_placement(chain) -> bool:
        global ai_hand

        station_card = find_card_by_type(ai_hand, PrimaryObjectType.STATION)
        substation_card = find_card_by_type(ai_hand, PrimaryObjectType.SUBSTATION)
        load_card = find_card_by_type(ai_hand, PrimaryObjectType.LOAD)

        if (not chain.is_station_slot_free() and
            chain.is_substation_slot_free() and 
            chain.is_load_slot_free() and
            substation_card is not None and 
            load_card is not None):
            return True
        elif (chain.is_station_slot_free() and
            not chain.is_substation_slot_free() and 
            chain.is_load_slot_free() and
            station_card is not None and 
            load_card is not None):
            return True
        elif (chain.is_station_slot_free() and
            chain.is_substation_slot_free() and 
            not chain.is_load_slot_free() and
            station_card is not None and 
            substation_card is not None):
            return True
        elif (chain.is_station_slot_free() and
            not chain.is_substation_slot_free() and 
            not chain.is_load_slot_free() and
            station_card is not None):
            return True
        elif (not chain.is_station_slot_free() and
            chain.is_substation_slot_free() and 
            not chain.is_load_slot_free() and
            substation_card is not None):
            return True
        elif (not chain.is_station_slot_free() and
            not chain.is_substation_slot_free() and 
            chain.is_load_slot_free() and
            load_card is not None):
            return True
        else:
            return False

    def get_number_cards_by_type(hand, primary_object_type):
        number = 0
        for card in hand:
            if card.get_primary_object().get_primary_object_type() == primary_object_type:
                number += 1
        return number

    def find_card_by_type(hand, primary_object_type):
        for card in hand:
            if card.get_primary_object().get_primary_object_type() == primary_object_type:
                return card
        return None

    def find_protection_card(hand, protection_types):
        """Найти карту защиты определенного типа"""
        for card in hand:
            if (card.get_ability() is not None and 
                card.get_ability().get_protection() is not None and 
                card.get_ability().get_protection().get_protection_type() in protection_types):
                return card
        return None

    def find_special_card(hand, special_ability_type):
        for card in hand:
            if (card.get_ability() is not None and 
                card.get_ability().get_special_action() is not None and 
                card.get_ability().get_special_action().get_special_ability_type() == special_ability_type):
                return card
        return None

    def play_ai_card(card, chain, action_type):
        """Играть карту ИИ в указанную цепочку"""
        global ai_hand, game
        
        ai_player = game.players[1]
        
        # Определить слот для размещения карты
        slot_index = -1
        row = None
        if action_type == "remove_card":
            target_x = 1750
            target_y = 800
        elif action_type == "station":
            slot_index = 2
            row = chain.get_station_row()
            # Координаты для станции в цепочке ИИ
            target_x = 330 + (get_chain_index(chain) * 430) + 160  # Центр слота станции
            target_y = 135 + 80  # Позиция станции в цепочке ИИ
        elif action_type == "substation":
            slot_index = 2
            row = chain.get_substation_row()
            target_x = 330 + (get_chain_index(chain) * 430) + 160
            target_y = 135 + 160  # Позиция подстанции в цепочке ИИ
        elif action_type == "load":
            slot_index = 2
            row = chain.get_load_row()
            target_x = 330 + (get_chain_index(chain) * 430) + 160
            target_y = 135 + 240  # Позиция нагрузки в цепочке ИИ
        elif action_type == "main_protection_station":
            slot_index = 1
            row = chain.get_station_row()
            target_x = 330 + (get_chain_index(chain) * 430) + 80  # Позиция основной защиты
            target_y = 135 + 80
        elif action_type == "main_protection_substation":
            slot_index = 1
            row = chain.get_substation_row()
            target_x = 330 + (get_chain_index(chain) * 430) + 80
            target_y = 135 + 160
        elif action_type == "main_protection_load":
            slot_index = 1
            row = chain.get_load_row()
            target_x = 330 + (get_chain_index(chain) * 430) + 80
            target_y = 135 + 240
        elif action_type == "backup_protection_station":
            slot_index = 3
            row = chain.get_station_row()
            target_x = 330 + (get_chain_index(chain) * 430) + 240  # Позиция резервной защиты
            target_y = 135 + 80
        elif action_type == "backup_protection_substation":
            slot_index = 3
            row = chain.get_substation_row()
            target_x = 330 + (get_chain_index(chain) * 430) + 240
            target_y = 135 + 160
        elif action_type == "backup_protection_load":
            slot_index = 3
            row = chain.get_load_row()
            target_x = 330 + (get_chain_index(chain) * 430) + 240
            target_y = 135 + 240
        elif action_type == "second_backup_protection_station":
            slot_index = 4
            row = chain.get_station_row()
            target_x = 330 + (get_chain_index(chain) * 430) + 320  # Позиция второй резервной защиты
            target_y = 135 + 80
        elif action_type == "second_backup_protection_substation":
            slot_index = 4
            row = chain.get_substation_row()
            target_x = 330 + (get_chain_index(chain) * 430) + 320
            target_y = 135 + 160
        elif action_type == "second_backup_protection_load":
            slot_index = 4
            row = chain.get_load_row()
            target_x = 330 + (get_chain_index(chain) * 430) + 320
            target_y = 135 + 240
        elif action_type == "mpei_station":
            slot_index = 0
            row = chain.get_station_row()
            target_x = 330 + (get_chain_index(chain) * 430) + 0  # Позиция выпускника МЭИ
            target_y = 135 + 80
        elif action_type == "mpei_substation":
            slot_index = 0
            row = chain.get_substation_row()
            target_x = 330 + (get_chain_index(chain) * 430) + 0
            target_y = 135 + 160
        elif action_type == "mpei_load":
            slot_index = 0
            row = chain.get_load_row()
            target_x = 330 + (get_chain_index(chain) * 430) + 0
            target_y = 135 + 240
        elif action_type == "double_main_station":
            slot_index = 1
            row = chain.get_station_row()
            target_x = 330 + (get_chain_index(chain) * 430) + 80
            target_y = 135 + 80
        elif action_type == "double_main_substation":
            slot_index = 1
            row = chain.get_substation_row()
            target_x = 330 + (get_chain_index(chain) * 430) + 80
            target_y = 135 + 160
        elif action_type == "double_main_load":
            slot_index = 1
            row = chain.get_load_row()
            target_x = 330 + (get_chain_index(chain) * 430) + 80
            target_y = 135 + 240
        elif action_type == "double_backup_station":
            slot_index = 3
            row = chain.get_station_row()
            target_x = 330 + (get_chain_index(chain) * 430) + 240
            target_y = 135 + 80
        elif action_type == "double_backup_substation":
            slot_index = 3
            row = chain.get_substation_row()
            target_x = 330 + (get_chain_index(chain) * 430) + 240
            target_y = 135 + 160
        elif action_type == "double_backup_load":
            slot_index = 3
            row = chain.get_load_row()
            target_x = 330 + (get_chain_index(chain) * 430) + 240
            target_y = 135 + 240
        elif action_type == "double_second_backup_station":
            slot_index = 4
            row = chain.get_station_row()
            target_x = 330 + (get_chain_index(chain) * 430) + 320
            target_y = 135 + 80
        elif action_type == "double_second_backup_substation":
            slot_index = 4
            row = chain.get_substation_row()
            target_x = 330 + (get_chain_index(chain) * 430) + 320
            target_y = 135 + 160
        elif action_type == "double_second_backup_load":
            slot_index = 4
            row = chain.get_load_row()
            target_x = 330 + (get_chain_index(chain) * 430) + 320
            target_y = 135 + 240
            
        
        if row is not None and slot_index != -1:
            # Удалить карту из руки ИИ
            ai_player.hand.remove(card)
            ai_hand = ai_player.hand.copy()

            renpy.play("audio/sounds/card_slide.flac", channel="sound")
            renpy.show_screen("ai_card_move_animation", card=card, target_x=target_x, target_y=target_y)
            renpy.pause(0.6)  # Пауза для анимации
            
            # Разместить карту в слоте (аналогично функции place_card_in_slot для игрока)
            if slot_index == 0:  # Выпускник МЭИ
                row.set_mpei_graduate(card)
                if row.get_main_protection() is not None:
                    row.get_main_protection().get_ability().get_protection().set_is_immune_due_to_mpei_graduate(True)
                if row.get_backup_protection() is not None:
                    row.get_backup_protection().get_ability().get_protection().set_is_immune_due_to_mpei_graduate(True)
                if row.get_second_backup_protection() is not None:
                    row.get_second_backup_protection().get_ability().get_protection().set_is_immune_due_to_mpei_graduate(True)
            elif slot_index == 1:  # Основная защита
                if card.get_ability().get_special_action() is not None and card.get_ability().get_special_action().get_special_ability_type() == SpecialAbilityType.DOUBLE_SET:
                    row.get_main_protection().get_ability().get_protection().set_is_doubled(True, card)
                    protection_effect_number = row.get_main_protection().get_ability().get_protection().get_protection_effect_number()
                    row.get_main_protection().get_ability().get_protection().set_protection_effect_number(protection_effect_number + 1)
                    refresh_protection_effect_numbers(chain)
                else:    
                    row.set_main_protection(card)
                    row.get_main_protection().get_ability().get_protection().set_protection_effect_number(1)
                if row.get_mpei_graduate() is not None:
                    row.get_main_protection().get_ability().get_protection().set_is_immune_due_to_mpei_graduate(True)
                update_primary_object_protection_number(chain, row, card, slot_index)
            elif slot_index == 2:  # Первичный объект
                row.set_primary_object(card)
                refresh_protection_effect_numbers(chain)
            elif slot_index == 3:  # Резервная защита
                if card.get_ability().get_special_action() is not None and card.get_ability().get_special_action().get_special_ability_type() == SpecialAbilityType.DOUBLE_SET:
                    row.get_backup_protection().get_ability().get_protection().set_is_doubled(True, card)
                    protection_effect_number = row.get_backup_protection().get_ability().get_protection().get_protection_effect_number()
                    row.get_backup_protection().get_ability().get_protection().set_protection_effect_number(protection_effect_number + 1)
                    refresh_protection_effect_numbers(chain)
                else:   
                    row.set_backup_protection(card)
                    row.get_backup_protection().get_ability().get_protection().set_protection_effect_number(1)
                if row.get_mpei_graduate() is not None:
                    row.get_backup_protection().get_ability().get_protection().set_is_immune_due_to_mpei_graduate(True)
                update_primary_object_protection_number(chain, row, card, slot_index)
            elif slot_index == 4:  # Вторая резервная защита
                if card.get_ability().get_special_action() is not None and card.get_ability().get_special_action().get_special_ability_type() == SpecialAbilityType.DOUBLE_SET:
                    row.get_second_backup_protection().get_ability().get_protection().set_is_doubled(True, card)
                    protection_effect_number = row.get_second_backup_protection().get_ability().get_protection().get_protection_effect_number()
                    row.get_second_backup_protection().get_ability().get_protection().set_protection_effect_number(protection_effect_number + 1)
                    refresh_protection_effect_numbers(chain)
                else:   
                    row.set_second_backup_protection(card)
                    row.get_second_backup_protection().get_ability().get_protection().set_protection_effect_number(1)
                if row.get_mpei_graduate() is not None:
                    row.get_second_backup_protection().get_ability().get_protection().set_is_immune_due_to_mpei_graduate(True)
                update_primary_object_protection_number(chain, row, card, slot_index)
        elif action_type == "remove_card":
            ai_player.hand.remove(card)
            ai_hand = ai_player.hand.copy()

            renpy.play("audio/sounds/card_slide.flac", channel="sound")
            renpy.show_screen("ai_card_move_animation", card=card, target_x=target_x, target_y=target_y)
            renpy.pause(0.6)

    def get_chain_index(chain):
        """Получить индекс цепочки в списке цепочек ИИ"""
        ai_player = game.players[1]
        for i, ch in enumerate(ai_player.chain):
            if ch == chain:
                return i
        return 0
#------------------------------------------------------
    def ai_make_move_on_attack_phase():
        global game, ai_hand
        
        ai_player = game.players[1]  # ИИ всегда второй игрок
        ai_hand = ai_player.hand
        human_player = game.players[0]

        # Стратегия ИИ в фазе атаки:
        # 1. Сначала атаковать незащищенные объекты противника
        # 2. Использовать карты атаки на защиты противника
        # 3. Убирать выпускников МЭИ с важных объектов
        # 4. Сбрасывать ненужные карты
        
        played_card = False
        played_cards_number = 0
        
        player_cards_to_play_for_attack_phase = 4 + sum(chain.is_complete() for chain in ai_player.chain)

        # Попытка 1: Атаковать в первую очередь незащищенные первичные объекты противника (с двумя или тремя объектами)
        for chain in human_player.chain:
            try_ai_use_SC_card(chain)

        # Попытка 2: Использовать "Работу мечты" для удаления выпускников МЭИ
        dream_job_card = find_special_card(ai_hand, SpecialAbilityType.DREAM_JOB)
        if dream_job_card:
            for chain in human_player.chain:
                # Найти объект с выпускником МЭИ для атаки
                if chain.get_station_row().get_mpei_graduate() is not None:
                    play_ai_attack_card(dream_job_card, chain, "dream_job_station")
                    break
                elif chain.get_substation_row().get_mpei_graduate() is not None:
                    play_ai_attack_card(dream_job_card, chain, "dream_job_substation")
                    break
                elif chain.get_load_row().get_mpei_graduate() is not None:
                    play_ai_attack_card(dream_job_card, chain, "dream_job_load")
                    break

        # Попытка 3: Использовать "Кибератаку" для вывода из строя всех защит
        cyber_attack_card = find_special_card(ai_hand, SpecialAbilityType.CYBER_ATTACK)
        if cyber_attack_card and len(ai_hand) > 1:
            for chain in human_player.chain:
                # Атаковать наиболее защищенную цепочку
                is_there_more_one_protection_in_station_row = ((chain.get_station_row().get_main_protection() is not None and 
                chain.get_station_row().get_backup_protection() is not None) or

                (chain.get_station_row().get_main_protection() is not None and 
                chain.get_station_row().get_second_backup_protection() is not None) or
                
                (chain.get_station_row().get_backup_protection() is not None and 
                chain.get_station_row().get_second_backup_protection() is not None))

                is_there_more_one_protection_in_substation_row = ((chain.get_substation_row().get_main_protection() is not None and 
                chain.get_substation_row().get_backup_protection() is not None) or

                (chain.get_substation_row().get_main_protection() is not None and 
                chain.get_substation_row().get_second_backup_protection() is not None) or
                
                (chain.get_substation_row().get_backup_protection() is not None and 
                chain.get_substation_row().get_second_backup_protection() is not None))

                is_there_more_one_protection_in_load_row = ((chain.get_load_row().get_main_protection() is not None and 
                chain.get_load_row().get_backup_protection() is not None) or

                (chain.get_load_row().get_main_protection() is not None and 
                chain.get_load_row().get_second_backup_protection() is not None) or
                
                (chain.get_load_row().get_backup_protection() is not None and 
                chain.get_load_row().get_second_backup_protection() is not None))

                if chain.can_attack_station_protections() and is_there_more_one_protection_in_station_row:
                    play_ai_attack_card(cyber_attack_card, chain, "cyber_attack_station")
                    break
                elif chain.can_attack_substation_protections() and is_there_more_one_protection_in_substation_row:
                    play_ai_attack_card(cyber_attack_card, chain, "cyber_attack_substation")
                    break
                elif chain.can_attack_load_protections() and is_there_more_one_protection_in_load_row:
                    play_ai_attack_card(cyber_attack_card, chain, "cyber_attack_load")
                    break

        # Попытка 4: Атаковать незащищенные первичные объекты противника (с двумя или тремя объектами)
        for chain in human_player.chain:
            try_ai_use_SC_card(chain)
        # Попытка 5: Использовать "Ошибку уставки" для вывода из строя отдельных защит
        # setting_error_card_1 = find_special_card(ai_hand, SpecialAbilityType.SETTING_ERROR)
        # setting_error_card_2 = find_special_card(ai_hand, SpecialAbilityType.SETTING_ERROR)
        # setting_error_cards = list(filter(None, [setting_error_card_1, setting_error_card_2]))
        # setting_error_cards = [card for card in ai_hand if has_special_ability(card, SpecialAbilityType.SETTING_ERROR)][:2]

        def has_special_ability(card, ability_type):
            ability = card.get_ability()
            if ability is None:
                return False
            action = ability.get_special_action()
            if action is None:
                return False
            return action.get_special_ability_type() == ability_type

        setting_error_cards = [card for card in ai_hand if has_special_ability(card, SpecialAbilityType.SETTING_ERROR)][:2]

        mf_cards = find_short_circuit_cards_MF(ai_hand)
        ground_cards = find_short_circuit_cards_GROUND(ai_hand)
        sc_cards = mf_cards + ground_cards

        if (len(setting_error_cards) == 1 and len(sc_cards) > 1) or len(setting_error_cards) > 1:
            for chain in human_player.chain:
                does_chain_contain_at_least_two_primary_objects = (
                    ((chain.get_station_row().get_primary_object() is not None and
                    chain.get_substation_row().get_primary_object() is not None and
                    chain.get_load_row().get_primary_object() is not None) or

                    (chain.get_station_row().get_primary_object() is None and
                    chain.get_substation_row().get_primary_object() is not None and
                    chain.get_load_row().get_primary_object() is not None) or

                    (chain.get_station_row().get_primary_object() is not None and
                    chain.get_substation_row().get_primary_object() is None and
                    chain.get_load_row().get_primary_object() is not None) or

                    (chain.get_station_row().get_primary_object() is not None and
                    chain.get_substation_row().get_primary_object() is not None and
                    chain.get_load_row().get_primary_object() is None)))

                if does_chain_contain_at_least_two_primary_objects:
                    can_reset_to_zero_and_use_MF_sc_card_for_station = False
                    can_reset_to_zero_and_use_GROUND_sc_card_for_station = False

                    can_reset_to_zero_and_use_MF_sc_card_for_substation = False
                    can_reset_to_zero_and_use_GROUND_sc_card_for_substation = False

                    can_reset_to_zero_and_use_MF_sc_card_for_load = False
                    can_reset_to_zero_and_use_GROUND_sc_card_for_load = False
                    if len(setting_error_cards) == 1:
                        station_row = chain.get_station_row()
                        if station_row.get_primary_object() is not None:
                            can_reset_to_zero_and_use_MF_sc_card_for_station = (station_row.get_primary_object().get_primary_object().get_mf_protection_number() == 1 and
                                any(
                                    card.get_short_circuit().get_short_circuit_type() == ShortCircuitType.MF and
                                    card not in setting_error_cards
                                    for card in sc_cards
                                ))
                            can_reset_to_zero_and_use_GROUND_sc_card_for_station = (station_row.get_primary_object().get_primary_object().get_ground_protection_number() == 1 and
                                any(
                                    card.get_short_circuit().get_short_circuit_type() == ShortCircuitType.GROUND and
                                    card not in setting_error_cards
                                    for card in sc_cards
                                )) 

                        substation_row = chain.get_substation_row()
                        if substation_row.get_primary_object() is not None:
                            can_reset_to_zero_and_use_MF_sc_card_for_substation = (substation_row.get_primary_object().get_primary_object().get_mf_protection_number() == 1 and
                                any(
                                    card.get_short_circuit().get_short_circuit_type() == ShortCircuitType.MF and
                                    card not in setting_error_cards
                                    for card in sc_cards
                                )) 
                            can_reset_to_zero_and_use_GROUND_sc_card_for_substation = (substation_row.get_primary_object().get_primary_object().get_ground_protection_number() == 1 and
                                any(
                                    card.get_short_circuit().get_short_circuit_type() == ShortCircuitType.GROUND and
                                    card not in setting_error_cards
                                    for card in sc_cards
                                )) 

                        load_row = chain.get_load_row()
                        if load_row.get_primary_object() is not None:
                            can_reset_to_zero_and_use_MF_sc_card_for_load = (load_row.get_primary_object().get_primary_object().get_mf_protection_number() == 1 and
                                any(
                                    card.get_short_circuit().get_short_circuit_type() == ShortCircuitType.MF and
                                    card not in setting_error_cards
                                    for card in sc_cards
                                )) 
                            can_reset_to_zero_and_use_GROUND_sc_card_for_load = (load_row.get_primary_object().get_primary_object().get_ground_protection_number() == 1 and
                                any(
                                    card.get_short_circuit().get_short_circuit_type() == ShortCircuitType.GROUND and
                                    card not in setting_error_cards
                                    for card in sc_cards
                                )) 
                    else:
                        station_row = chain.get_station_row()
                        if station_row.get_primary_object() is not None:
                            can_reset_to_zero_and_use_MF_sc_card_for_station = ((station_row.get_primary_object().get_primary_object().get_mf_protection_number() == 2 and
                                any(
                                    card.get_short_circuit().get_short_circuit_type() == ShortCircuitType.MF and
                                    card not in setting_error_cards
                                    for card in sc_cards
                                )) or
                                (station_row.get_primary_object().get_primary_object().get_mf_protection_number() == 1 and
                                all(
                                    card.get_short_circuit().get_short_circuit_type() == ShortCircuitType.MF
                                    for card in sc_cards
                                )))
                            can_reset_to_zero_and_use_GROUND_sc_card_for_station = ((station_row.get_primary_object().get_primary_object().get_ground_protection_number() == 2 and
                                any(
                                    card.get_short_circuit().get_short_circuit_type() == ShortCircuitType.GROUND and
                                    card not in setting_error_cards
                                    for card in sc_cards
                                )) or
                                (station_row.get_primary_object().get_primary_object().get_ground_protection_number() == 1 and
                                all(
                                    card.get_short_circuit().get_short_circuit_type() == ShortCircuitType.GROUND
                                    for card in sc_cards
                                )))

                        substation_row = chain.get_substation_row()
                        if substation_row.get_primary_object() is not None:
                            can_reset_to_zero_and_use_MF_sc_card_for_substation = ((substation_row.get_primary_object().get_primary_object().get_mf_protection_number() == 2 and
                                any(
                                    card.get_short_circuit().get_short_circuit_type() == ShortCircuitType.MF and
                                    card not in setting_error_cards
                                    for card in sc_cards
                                )) or
                                (substation_row.get_primary_object().get_primary_object().get_mf_protection_number() == 1 and
                                all(
                                    card.get_short_circuit().get_short_circuit_type() == ShortCircuitType.MF
                                    for card in sc_cards
                                )))
                            can_reset_to_zero_and_use_GROUND_sc_card_for_substation = ((substation_row.get_primary_object().get_primary_object().get_ground_protection_number() == 2 and
                                any(
                                    card.get_short_circuit().get_short_circuit_type() == ShortCircuitType.GROUND and
                                    card not in setting_error_cards
                                    for card in sc_cards
                                )) or
                                (substation_row.get_primary_object().get_primary_object().get_ground_protection_number() == 1 and
                                all(
                                    card.get_short_circuit().get_short_circuit_type() == ShortCircuitType.GROUND
                                    for card in sc_cards
                                )))

                        load_row = chain.get_load_row()
                        if load_row.get_primary_object() is not None:
                            can_reset_to_zero_and_use_MF_sc_card_for_load = ((load_row.get_primary_object().get_primary_object().get_mf_protection_number() == 2 and
                                any(
                                    card.get_short_circuit().get_short_circuit_type() == ShortCircuitType.MF and
                                    card not in setting_error_cards
                                    for card in sc_cards
                                )) or
                                (load_row.get_primary_object().get_primary_object().get_mf_protection_number() == 1 and
                                all(
                                    card.get_short_circuit().get_short_circuit_type() == ShortCircuitType.MF
                                    for card in sc_cards
                                )))
                            can_reset_to_zero_and_use_GROUND_sc_card_for_load = ((load_row.get_primary_object().get_primary_object().get_ground_protection_number() == 2 and
                                any(
                                    card.get_short_circuit().get_short_circuit_type() == ShortCircuitType.GROUND and
                                    card not in setting_error_cards
                                    for card in sc_cards
                                )) or
                                (load_row.get_primary_object().get_primary_object().get_ground_protection_number() == 1 and
                                all(
                                    card.get_short_circuit().get_short_circuit_type() == ShortCircuitType.GROUND
                                    for card in sc_cards
                                )))

                    station_row = chain.get_station_row()
                    if (station_row.get_main_protection() is not None and
                        station_row.get_mpei_graduate() is None and
                        station_row.get_main_protection().get_ability().get_protection().get_protection_effect_number() > 0 and
                        (can_reset_to_zero_and_use_MF_sc_card_for_station or can_reset_to_zero_and_use_GROUND_sc_card_for_station)):
                        
                        play_setting_error_card(setting_error_cards, 
                            can_reset_to_zero_and_use_MF_sc_card_for_station, 
                            can_reset_to_zero_and_use_GROUND_sc_card_for_station, 
                            sc_cards, 
                            chain, 
                            "setting_error_station_main", 
                            "attack_station")
                        break
                        
                    if (station_row.get_backup_protection() is not None and
                        station_row.get_mpei_graduate() is None and
                        station_row.get_backup_protection().get_ability().get_protection().get_protection_effect_number() > 0 and
                        (can_reset_to_zero_and_use_MF_sc_card_for_station or can_reset_to_zero_and_use_GROUND_sc_card_for_station)):

                        play_setting_error_card(setting_error_cards, 
                            can_reset_to_zero_and_use_MF_sc_card_for_station, 
                            can_reset_to_zero_and_use_GROUND_sc_card_for_station, 
                            sc_cards, 
                            chain, 
                            "setting_error_station_backup", 
                            "attack_station")
                        break
                    
                    if (station_row.get_second_backup_protection() is not None and
                        station_row.get_mpei_graduate() is None and
                        station_row.get_second_backup_protection().get_ability().get_protection().get_protection_effect_number() > 0 and
                        (can_reset_to_zero_and_use_MF_sc_card_for_station or can_reset_to_zero_and_use_GROUND_sc_card_for_station)):

                        play_setting_error_card(setting_error_cards, 
                            can_reset_to_zero_and_use_MF_sc_card_for_station, 
                            can_reset_to_zero_and_use_GROUND_sc_card_for_station, 
                            sc_cards, 
                            chain, 
                            "setting_error_station_second_backup", 
                            "attack_station")
                        break

                    substation_row = chain.get_substation_row()
                    if (substation_row.get_main_protection() is not None and
                        substation_row.get_mpei_graduate() is None and
                        substation_row.get_main_protection().get_ability().get_protection().get_protection_effect_number() > 0 and
                        (can_reset_to_zero_and_use_MF_sc_card_for_substation or can_reset_to_zero_and_use_GROUND_sc_card_for_substation)):

                        play_setting_error_card(setting_error_cards, 
                            can_reset_to_zero_and_use_MF_sc_card_for_substation, 
                            can_reset_to_zero_and_use_GROUND_sc_card_for_substation, 
                            sc_cards, 
                            chain, 
                            "setting_error_substation_main", 
                            "attack_substation")
                        break

                    if (substation_row.get_backup_protection() is not None and
                        substation_row.get_mpei_graduate() is None and
                        substation_row.get_backup_protection().get_ability().get_protection().get_protection_effect_number() > 0 and
                        (can_reset_to_zero_and_use_MF_sc_card_for_substation or can_reset_to_zero_and_use_GROUND_sc_card_for_substation)):

                        play_setting_error_card(setting_error_cards, 
                            can_reset_to_zero_and_use_MF_sc_card_for_substation, 
                            can_reset_to_zero_and_use_GROUND_sc_card_for_substation, 
                            sc_cards, 
                            chain, 
                            "setting_error_substation_backup", 
                            "attack_substation")
                        break
                    
                    if (substation_row.get_second_backup_protection() is not None and
                        substation_row.get_mpei_graduate() is None and
                        substation_row.get_second_backup_protection().get_ability().get_protection().get_protection_effect_number() > 0 and
                        (can_reset_to_zero_and_use_MF_sc_card_for_substation or can_reset_to_zero_and_use_GROUND_sc_card_for_substation)):

                        play_setting_error_card(setting_error_cards, 
                            can_reset_to_zero_and_use_MF_sc_card_for_substation, 
                            can_reset_to_zero_and_use_GROUND_sc_card_for_substation, 
                            sc_cards, 
                            chain, 
                            "setting_error_substation_second_backup", 
                            "attack_substation")
                        break
                    
                    load_row = chain.get_load_row()
                    if (load_row.get_main_protection() is not None and
                        load_row.get_mpei_graduate() is None and
                        load_row.get_main_protection().get_ability().get_protection().get_protection_effect_number() > 0 and
                        (can_reset_to_zero_and_use_MF_sc_card_for_load or can_reset_to_zero_and_use_GROUND_sc_card_for_load)):

                        play_setting_error_card(setting_error_cards, 
                            can_reset_to_zero_and_use_MF_sc_card_for_load, 
                            can_reset_to_zero_and_use_GROUND_sc_card_for_load, 
                            sc_cards, 
                            chain,
                            "setting_error_load_main", 
                            "attack_load")
                        break

                    if (load_row.get_backup_protection() is not None and
                        load_row.get_mpei_graduate() is None and
                        load_row.get_backup_protection().get_ability().get_protection().get_protection_effect_number() > 0 and
                        (can_reset_to_zero_and_use_MF_sc_card_for_load or can_reset_to_zero_and_use_GROUND_sc_card_for_load)):

                        play_setting_error_card(setting_error_cards, 
                            can_reset_to_zero_and_use_MF_sc_card_for_load, 
                            can_reset_to_zero_and_use_GROUND_sc_card_for_load, 
                            sc_cards, 
                            chain, 
                            "setting_error_load_backup", 
                            "attack_load")
                        break
                    
                    if (load_row.get_second_backup_protection() is not None and
                        load_row.get_mpei_graduate() is None and
                        load_row.get_second_backup_protection().get_ability().get_protection().get_protection_effect_number() > 0 and
                        (can_reset_to_zero_and_use_MF_sc_card_for_load or can_reset_to_zero_and_use_GROUND_sc_card_for_load)):

                        play_setting_error_card(setting_error_cards, 
                            can_reset_to_zero_and_use_MF_sc_card_for_load, 
                            can_reset_to_zero_and_use_GROUND_sc_card_for_load, 
                            sc_cards, 
                            chain, 
                            "setting_error_load_second_backup", 
                            "attack_load")
                        break

    def try_ai_use_SC_card(chain):
        global ai_hand
        does_chain_contain_at_least_two_primary_objects = (
            ((chain.get_station_row().get_primary_object() is not None and
            chain.get_substation_row().get_primary_object() is not None and
            chain.get_load_row().get_primary_object() is not None) or

            (chain.get_station_row().get_primary_object() is None and
            chain.get_substation_row().get_primary_object() is not None and
            chain.get_load_row().get_primary_object() is not None) or

            (chain.get_station_row().get_primary_object() is not None and
            chain.get_substation_row().get_primary_object() is None and
            chain.get_load_row().get_primary_object() is not None) or

            (chain.get_station_row().get_primary_object() is not None and
            chain.get_substation_row().get_primary_object() is not None and
            chain.get_load_row().get_primary_object() is None)))
            
        while does_chain_contain_at_least_two_primary_objects:
            # Проверить станцию
            station_row = chain.get_station_row()
            if (station_row.get_primary_object() is not None):

                # Найти подходящую карту КЗ для атаки
                sc_card_MF = find_short_circuit_card_MF(ai_hand)
                sc_card_GROUND = find_short_circuit_card_GROUND(ai_hand)
                if sc_card_MF and chain.can_attack_station_primary_object(sc_card_MF):
                    play_ai_attack_card(sc_card_MF, chain, "attack_station")
                    continue
                elif sc_card_GROUND and chain.can_attack_station_primary_object(sc_card_GROUND):
                    play_ai_attack_card(sc_card_GROUND, chain, "attack_station")
                    continue
            
            # Проверить подстанцию
            substation_row = chain.get_substation_row()
            if (substation_row.get_primary_object() is not None):
                
                sc_card_MF = find_short_circuit_card_MF(ai_hand)
                sc_card_GROUND = find_short_circuit_card_GROUND(ai_hand)
                if sc_card_MF and chain.can_attack_substation_primary_object(sc_card_MF):
                    play_ai_attack_card(sc_card_MF, chain, "attack_substation")
                    continue
                elif sc_card_GROUND and chain.can_attack_substation_primary_object(sc_card_GROUND):
                    play_ai_attack_card(sc_card_GROUND, chain, "attack_substation")
                    continue
            
            # Проверить нагрузку
            load_row = chain.get_load_row()
            if (load_row.get_primary_object() is not None):

                sc_card_MF = find_short_circuit_card_MF(ai_hand)
                sc_card_GROUND = find_short_circuit_card_GROUND(ai_hand)
                if sc_card_MF and chain.can_attack_load_primary_object(sc_card_MF):
                    play_ai_attack_card(sc_card_MF, chain, "attack_load")
                    continue
                elif sc_card_GROUND and chain.can_attack_load_primary_object(sc_card_GROUND):
                    play_ai_attack_card(sc_card_GROUND, chain, "attack_load")
                    continue
            
            does_chain_contain_at_least_two_primary_objects = False

    def play_setting_error_card(setting_error_cards, 
        can_reset_to_zero_and_use_MF_sc_card, 
        can_reset_to_zero_and_use_GROUND_sc_card,
        sc_cards,
        chain, 
        action_type_for_setting_error, 
        action_type_for_sc_card):
        # if len(setting_error_cards) == 1:
        if can_reset_to_zero_and_use_MF_sc_card:
            play_ai_attack_card(setting_error_cards[0], chain, action_type_for_setting_error)
            sc_cards.remove(setting_error_cards[0])
            sc_card_MF = find_short_circuit_card_MF(sc_cards)
            play_ai_attack_card(sc_card_MF, chain, action_type_for_sc_card)
        elif can_reset_to_zero_and_use_GROUND_sc_card:
            play_ai_attack_card(setting_error_cards[0], chain, action_type_for_setting_error)
            sc_cards.remove(setting_error_cards[0])
            sc_card_GROUND = find_short_circuit_card_GROUND(sc_cards)
            play_ai_attack_card(sc_card_GROUND, chain, action_type_for_sc_card)

    def find_short_circuit_cards_MF(hand):
        return [
            card for card in hand
            if card.get_short_circuit() is not None and
            card.get_short_circuit().get_short_circuit_type() == ShortCircuitType.MF
        ]

    def find_short_circuit_cards_GROUND(hand):
        return [
            card for card in hand
            if card.get_short_circuit() is not None and
            card.get_short_circuit().get_short_circuit_type() == ShortCircuitType.GROUND
        ]

    def find_short_circuit_card_MF(hand):
        for card in hand:
            if card.get_short_circuit().get_short_circuit_type() == ShortCircuitType.MF:
                return card
        return None

    def find_short_circuit_card_GROUND(hand):
        for card in hand:
            if card.get_short_circuit().get_short_circuit_type() == ShortCircuitType.GROUND:
                return card
        return None

    def play_ai_attack_card(card, chain, action_type):
        """Играть карту атаки ИИ в указанную цепочку противника"""
        global ai_hand, game
        
        ai_player = game.players[1]
        
        # Определить слот для атаки
        slot_index = -1
        row = None
        target_x = 0
        target_y = 0
        
        # Определяем координаты цели в зависимости от типа действия
        if action_type.startswith("attack_"):
            slot_index = 2  # Первичный объект
            if action_type == "attack_station":
                row = chain.get_station_row()
                # Координаты для станции в цепочке игрока
                target_x = 330 + (get_player_chain_index(chain) * 430) + 160  # Центр слота станции
                target_y = 575 + 80  # Позиция станции в цепочке игрока
            elif action_type == "attack_substation":
                row = chain.get_substation_row()
                target_x = 330 + (get_player_chain_index(chain) * 430) + 160
                target_y = 575 + 160  # Позиция подстанции в цепочке игрока
            elif action_type == "attack_load":
                row = chain.get_load_row()
                target_x = 330 + (get_player_chain_index(chain) * 430) + 160
                target_y = 575 + 240  # Позиция нагрузки в цепочке игрока
        
        elif action_type.startswith("dream_job_"):
            slot_index = 0  # Выпускник МЭИ
            if action_type == "dream_job_station":
                row = chain.get_station_row()
                target_x = 330 + (get_player_chain_index(chain) * 430) + 0  # Позиция выпускника МЭИ
                target_y = 575 + 80
            elif action_type == "dream_job_substation":
                row = chain.get_substation_row()
                target_x = 330 + (get_player_chain_index(chain) * 430) + 0
                target_y = 575 + 160
            elif action_type == "dream_job_load":
                row = chain.get_load_row()
                target_x = 330 + (get_player_chain_index(chain) * 430) + 0
                target_y = 575 + 240
        
        elif action_type.startswith("cyber_attack_"):
            # Кибератака может быть применена к любому слоту с защитой
            if action_type == "cyber_attack_station":
                row = chain.get_station_row()
                # Найти первый доступный слот с защитой
                if row.get_main_protection() is not None:
                    slot_index = 1
                    target_x = 330 + (get_player_chain_index(chain) * 430) + 80  # Основная защита
                    target_y = 575 + 80
                elif row.get_backup_protection() is not None:
                    slot_index = 3
                    target_x = 330 + (get_player_chain_index(chain) * 430) + 240  # Резервная защита
                    target_y = 575 + 80
                elif row.get_second_backup_protection() is not None:
                    slot_index = 4
                    target_x = 330 + (get_player_chain_index(chain) * 430) + 320  # Вторая резервная защита
                    target_y = 575 + 80
            elif action_type == "cyber_attack_substation":
                row = chain.get_substation_row()
                if row.get_main_protection() is not None:
                    slot_index = 1
                    target_x = 330 + (get_player_chain_index(chain) * 430) + 80
                    target_y = 575 + 160
                elif row.get_backup_protection() is not None:
                    slot_index = 3
                    target_x = 330 + (get_player_chain_index(chain) * 430) + 240
                    target_y = 575 + 160
                elif row.get_second_backup_protection() is not None:
                    slot_index = 4
                    target_x = 330 + (get_player_chain_index(chain) * 430) + 320
                    target_y = 575 + 160
            elif action_type == "cyber_attack_load":
                row = chain.get_load_row()
                if row.get_main_protection() is not None:
                    slot_index = 1
                    target_x = 330 + (get_player_chain_index(chain) * 430) + 80
                    target_y = 575 + 240
                elif row.get_backup_protection() is not None:
                    slot_index = 3
                    target_x = 330 + (get_player_chain_index(chain) * 430) + 240
                    target_y = 575 + 240
                elif row.get_second_backup_protection() is not None:
                    slot_index = 4
                    target_x = 330 + (get_player_chain_index(chain) * 430) + 320
                    target_y = 575 + 240
        
        elif action_type.startswith("setting_error_"):
            if "main" in action_type:
                slot_index = 1  # Основная защита
            elif "backup" in action_type:
                slot_index = 3  # Резервная защита
            elif "second_backup" in action_type:
                slot_index = 4  # Вторая резервная защита
            
            if "station" in action_type:
                row = chain.get_station_row()
                target_y = 575 + 80
            elif "substation" in action_type:
                row = chain.get_substation_row()
                target_y = 575 + 160
            elif "load" in action_type:
                row = chain.get_load_row()
                target_y = 575 + 240
            
            # Устанавливаем X координату в зависимости от типа защиты
            if slot_index == 1:
                target_x = 330 + (get_player_chain_index(chain) * 430) + 80
            elif slot_index == 3:
                target_x = 330 + (get_player_chain_index(chain) * 430) + 240
            elif slot_index == 4:
                target_x = 330 + (get_player_chain_index(chain) * 430) + 320

        if row is not None and slot_index != -1:
            # Показать анимацию перемещения карты атаки
            renpy.play("audio/sounds/card_slide.flac", channel="sound")
            renpy.show_screen("ai_attack_card_move_animation", card=card, target_x=target_x, target_y=target_y)
            renpy.pause(1.0)  # Пауза для анимации
            
            # Удалить карту из руки ИИ
            ai_player.hand.remove(card)
            ai_hand = ai_player.hand.copy()
            
            # Применить эффект карты
            if slot_index == 0:  # Выпускник МЭИ (удаление)
                row.set_mpei_graduate(None)
                if row.get_main_protection() is not None:
                    row.get_main_protection().get_ability().get_protection().set_is_immune_due_to_mpei_graduate(False)
                if row.get_backup_protection() is not None:
                    row.get_backup_protection().get_ability().get_protection().set_is_immune_due_to_mpei_graduate(False)
                if row.get_second_backup_protection() is not None:
                    row.get_second_backup_protection().get_ability().get_protection().set_is_immune_due_to_mpei_graduate(False)
            
            elif slot_index == 1 and row.get_main_protection() is not None:  # Основная защита
                if (card.get_ability().get_special_action() is not None and
                    (card.get_ability().get_special_action().get_special_ability_type() == SpecialAbilityType.SETTING_ERROR or
                    card.get_ability().get_special_action().get_special_ability_type() == SpecialAbilityType.CYBER_ATTACK)):
                    
                    if (not row.get_main_protection().get_ability().get_protection().get_is_immune_due_to_mpei_graduate() and 
                        row.get_main_protection().get_ability().get_protection().get_protection_effect_number() > 0):

                        update_primary_object_protection_number(chain, row, card, slot_index)

            elif slot_index == 2 and row.get_primary_object() is not None:  # Первичный объект (атака КЗ)
                if ((row.get_primary_object().get_primary_object().get_mf_protection_number() <= 0 and 
                    card.get_short_circuit().get_short_circuit_type() == ShortCircuitType.MF) or
                    (row.get_primary_object().get_primary_object().get_ground_protection_number() <= 0 and 
                    card.get_short_circuit().get_short_circuit_type() == ShortCircuitType.GROUND)):
                    
                    # Уничтожить объект и получить очки
                    if row.get_primary_object().get_primary_object().is_special_primary_object_type:
                        game.players[1].score += 2
                    else:
                        game.players[1].score += 1

                    if row.get_primary_object().get_primary_object().get_primary_object_type() == PrimaryObjectType.STATION:
                        if (row.get_backup_protection() is not None and 
                        chain.get_substation_row().get_primary_object() is not None and
                        row.get_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_MF):
                            protection_effect_number_to_delete = row.get_backup_protection().get_ability().get_protection().get_protection_effect_number()
                            protection_effect_number = chain.get_substation_row().get_primary_object().get_primary_object().get_mf_protection_number()
                            chain.get_substation_row().get_primary_object().get_primary_object().set_mf_protection_number(protection_effect_number - protection_effect_number_to_delete)
                        if (row.get_backup_protection() is not None and 
                        chain.get_substation_row().get_primary_object() is not None and
                        row.get_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_GROUND):
                            protection_effect_number_to_delete = row.get_backup_protection().get_ability().get_protection().get_protection_effect_number()
                            protection_effect_number = chain.get_substation_row().get_primary_object().get_primary_object().get_ground_protection_number()
                            chain.get_substation_row().get_primary_object().get_primary_object().set_ground_protection_number(protection_effect_number - protection_effect_number_to_delete)
                        if (row.get_second_backup_protection() is not None and 
                        chain.get_substation_row().get_primary_object() is not None and
                        row.get_second_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_MF):
                            protection_effect_number_to_delete = row.get_second_backup_protection().get_ability().get_protection().get_protection_effect_number()
                            protection_effect_number = chain.get_substation_row().get_primary_object().get_primary_object().get_mf_protection_number()
                            chain.get_substation_row().get_primary_object().get_primary_object().set_mf_protection_number(protection_effect_number - protection_effect_number_to_delete)
                        if (row.get_second_backup_protection() is not None and 
                        chain.get_substation_row().get_primary_object() is not None and
                        row.get_second_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_GROUND):
                            protection_effect_number_to_delete = row.get_second_backup_protection().get_ability().get_protection().get_protection_effect_number()
                            protection_effect_number = chain.get_substation_row().get_primary_object().get_primary_object().get_ground_protection_number()
                            chain.get_substation_row().get_primary_object().get_primary_object().set_ground_protection_number(protection_effect_number - protection_effect_number_to_delete)
                
                    if row.get_primary_object().get_primary_object().get_primary_object_type() == PrimaryObjectType.SUBSTATION:
                        if (row.get_backup_protection() is not None and 
                        chain.get_load_row().get_primary_object() is not None and
                        row.get_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_MF):
                            protection_effect_number_to_delete = row.get_backup_protection().get_ability().get_protection().get_protection_effect_number()
                            protection_effect_number = chain.get_load_row().get_primary_object().get_primary_object().get_mf_protection_number()
                            chain.get_load_row().get_primary_object().get_primary_object().set_mf_protection_number(protection_effect_number - protection_effect_number_to_delete)
                        if (row.get_backup_protection() is not None and 
                        chain.get_load_row().get_primary_object() is not None and
                        row.get_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_GROUND):
                            protection_effect_number_to_delete = row.get_backup_protection().get_ability().get_protection().get_protection_effect_number()
                            protection_effect_number = chain.get_load_row().get_primary_object().get_primary_object().get_ground_protection_number()
                            chain.get_load_row().get_primary_object().get_primary_object().set_ground_protection_number(protection_effect_number - protection_effect_number_to_delete)
                        if (row.get_second_backup_protection() is not None and 
                        chain.get_load_row().get_primary_object() is not None and
                        row.get_second_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_MF):
                            protection_effect_number_to_delete = row.get_second_backup_protection().get_ability().get_protection().get_protection_effect_number()
                            protection_effect_number = chain.get_load_row().get_primary_object().get_primary_object().get_mf_protection_number()
                            chain.get_load_row().get_primary_object().get_primary_object().set_mf_protection_number(protection_effect_number - protection_effect_number_to_delete)
                        if (row.get_second_backup_protection() is not None and 
                        chain.get_load_row().get_primary_object() is not None and
                        row.get_second_backup_protection().get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_GROUND):
                            protection_effect_number_to_delete = row.get_second_backup_protection().get_ability().get_protection().get_protection_effect_number()
                            protection_effect_number = chain.get_load_row().get_primary_object().get_primary_object().get_ground_protection_number()
                            chain.get_load_row().get_primary_object().get_primary_object().set_ground_protection_number(protection_effect_number - protection_effect_number_to_delete)
                                    
                    # Удалить объект и все связанные с ним карты
                    row.set_primary_object(None)
                    row.set_mpei_graduate(None)
                    row.set_main_protection(None)
                    row.set_backup_protection(None)
                    row.set_second_backup_protection(None)
            
            elif slot_index == 3 and row.get_backup_protection() is not None:  # Резервная защита
                if (card.get_ability().get_special_action() is not None and
                    (card.get_ability().get_special_action().get_special_ability_type() == SpecialAbilityType.SETTING_ERROR or
                    card.get_ability().get_special_action().get_special_ability_type() == SpecialAbilityType.CYBER_ATTACK)):
                    if (not row.get_backup_protection().get_ability().get_protection().get_is_immune_due_to_mpei_graduate() and 
                        row.get_backup_protection().get_ability().get_protection().get_protection_effect_number() > 0):

                        update_primary_object_protection_number(chain, row, card, slot_index)
            
            elif slot_index == 4 and row.get_second_backup_protection() is not None:  # Вторая резервная защита
                if (card.get_ability().get_special_action() is not None and
                    (card.get_ability().get_special_action().get_special_ability_type() == SpecialAbilityType.SETTING_ERROR or
                    card.get_ability().get_special_action().get_special_ability_type() == SpecialAbilityType.CYBER_ATTACK)):
                    if (not row.get_second_backup_protection().get_ability().get_protection().get_is_immune_due_to_mpei_graduate() and 
                        row.get_second_backup_protection().get_ability().get_protection().get_protection_effect_number() > 0):

                        update_primary_object_protection_number(chain, row, card, slot_index)
            
            # Скрыть анимацию после применения карты
            renpy.hide_screen("ai_attack_card_move_animation")
            renpy.restart_interaction()

    def get_player_chain_index(chain):
        """Получить индекс цепочки в списке цепочек игрока"""
        human_player = game.players[0]
        for i, ch in enumerate(human_player.chain):
            if ch == chain:
                return i
        return 0
                        # protection_effect_number = row.get_second_backup_protection().get_ability().get_protection().get_protection_effect_number()
                        # row.get_second_backup_protection().get_ability().get_protection().set_protection_effect_number(protection_effect_number - 1)
            
            # Обновить счетчики защиты
            # refresh_protection_effect_numbers(chain)
    
    class ShortCircuitType(Enum):
        MF = "mf-kz"
        GROUND = "kz-na-zemlyu"

    class ShortCircuit:
        def __init__(self, short_circuit_type: ShortCircuitType):

            self.short_circuit_type = short_circuit_type

            if short_circuit_type == ShortCircuitType.MF:
                self.description = "Междуфазное короткое замыкание"
            elif short_circuit_type == ShortCircuitType.GROUND:
                self.description = "Короткое замыкание на землю"

        def get_short_circuit_type(self) -> ShortCircuitType:
            return self.short_circuit_type

    class SpecialAbilityType(Enum):
        SETTING_ERROR = "setting-error"
        CYBER_ATTACK = "cyberattack"
        DOUBLE_SET = "dvoynoy-komplekt"
        MPEI_GRADUATE = "vypusknik-mpei"
        DREAM_JOB = "dream-job"

    class SpecialAbility:
        def __init__(self, special_ability_type: SpecialAbilityType):

            self.special_ability_type = special_ability_type

            if special_ability_type == SpecialAbilityType.SETTING_ERROR:
                self.description = "Выбранная защита соперника выводится из работы"
            elif special_ability_type == SpecialAbilityType.CYBER_ATTACK:
                self.description = "Все защиты, установленные на выбранном объекте соперника, выводятся из работы"
            elif special_ability_type == SpecialAbilityType.DOUBLE_SET:
                self.description = "Удваивает одну вашу защиту"
            elif special_ability_type == SpecialAbilityType.MPEI_GRADUATE:
                self.description = "Защиты, установленные на вашем выбранном объекте, не восприимчивы к картам атаки"
            elif special_ability_type == SpecialAbilityType.DREAM_JOB:
                self.description = "Устраняет выпускника МЭИ на выбранном объекте соперника"
            
        def get_special_ability_type(self) -> SpecialAbilityType:
            return self.special_ability_type

        def get_description(self) -> str:
            return self.description

    class PrimaryObjectType(Enum):
        STATION = "station"
        SUBSTATION = "substation"
        LOAD = "load"

    class ProtectionType(Enum):
        MAIN = "main-protection"
        BACKUP_MF = "backup-sc-mf"
        BACKUP_GROUND = "backup-sc-ground"
        RZA_PROTECTION = "rza-protection"

    class Protection:
        def __init__(self, protection_type: ProtectionType, is_doubled = False, is_immune_due_to_mpei_graduate = False, protection_effect_number = 1):

            self.protection_type = protection_type
            self.is_doubled = is_doubled
            self.card_double_set = None
            self.is_immune_due_to_mpei_graduate = is_immune_due_to_mpei_graduate
            self.protection_effect_number = protection_effect_number

            if protection_type == ProtectionType.BACKUP_GROUND:
                self.description = "Защищает от КЗ на землю объект, на котором установлена, и нижестоящий объект"
            elif protection_type == ProtectionType.BACKUP_MF:
                self.description = "Защищает от МФ КЗ объект, на котором установлена, и нижестоящий объект"
            elif protection_type == ProtectionType.MAIN:
                self.description = "Защищает от МФ КЗ и КЗ на землю объект, на котором установлена"
            elif protection_type == ProtectionType.RZA_PROTECTION:
                self.description = "Выполняет функции основной и резервной защиты от всех видов КЗ"
            
        def get_protection_type(self) -> ProtectionType:
            return self.protection_type

        def get_is_doubled(self) -> bool:
            return self.is_doubled

        def get_card_double_set(self):
            return self.card_double_set

        def set_is_doubled(self, is_doubled, card_double_set):
            self.card_double_set = card_double_set
            self.is_doubled = is_doubled

        def get_is_immune_due_to_mpei_graduate(self) -> bool:
            return self.is_immune_due_to_mpei_graduate

        def set_is_immune_due_to_mpei_graduate(self, is_immune_due_to_mpei_graduate):
            self.is_immune_due_to_mpei_graduate = is_immune_due_to_mpei_graduate

        def get_protection_effect_number(self):
            return self.protection_effect_number

        def set_protection_effect_number(self, protection_effect_number):
            self.protection_effect_number = protection_effect_number

        def get_description(self) -> str:
            return self.description

    class PrimaryObject:
        def __init__(self, type: PrimaryObjectType, name: str, is_special_primary_object_type: bool):
            self.type = type
            self.name = name
            self.is_special_primary_object_type = is_special_primary_object_type
            self.mf_protection_number = 0
            self.ground_protection_number = 0
        
        def get_display_name(self) -> str:
            return self.name

        def get_primary_object_type(self) -> PrimaryObjectType:
            return self.type
        
        def is_special_primary_object_type(self) -> bool:
            return self.is_special_primary_object_type

        def remove_mf_protection(self):
            self.mf_protection_number -= 1

        def remove_ground_protection(self):
            self.ground_protection_number -= 1

        def add_mf_protection(self):
            self.mf_protection_number += 1

        def add_ground_protection(self):
            self.ground_protection_number += 1

        def reset_mf_protection(self):
            self.mf_protection_number = 0

        def reset_ground_protection(self):
            self.ground_protection_number = 0

        def get_mf_protection_number(self):
            return self.mf_protection_number

        def get_ground_protection_number(self):
            return self.ground_protection_number
    
        def set_mf_protection_number(self, mf_protection_number):
            self.mf_protection_number = mf_protection_number

        def set_ground_protection_number(self, ground_protection_number):
            self.ground_protection_number = ground_protection_number

        def add_protection(self, protection_type: ProtectionType):
            self.protections[protection_type] = True
            
        def is_protected(self, short_circuit_type: ShortCircuitType) -> bool:
            if short_circuit_type == ShortCircuitType.MF:
                return (self.protections[ProtectionType.MAIN_MF] or 
                        self.protections[ProtectionType.BACKUP_MF])
            else:
                return (self.protections[ProtectionType.MAIN_GROUND] or 
                        self.protections[ProtectionType.BACKUP_GROUND])
                        
        def is_immune_to_attacks(self) -> bool:
            return CardType.MSM_GRADUATE in self.enhancements

    class Ability:
        def __init__(self, 
                    protection: Protection,
                    special_action: SpecialAbility):

            self.protection = protection
            self.special_action = special_action
        
        def get_display_name(self) -> str:
            if self.protection:
                return self.protection.value
            elif self.special_action:
                return self.special_action.value
            return "Неизвестная способность"

        def get_protection(self) -> Protection:
            return self.protection

        def get_special_action(self) -> SpecialAbility:
            return self.special_action
        
        def is_protection(self) -> bool:
            return self.protection is not None
        
        def is_special_action(self) -> bool:
            return self.special_action is not None

        def get_description(self) -> str:
            if self.protection is not None:
                return self.protection.get_description()
            if self.special_action is not None:
                return self.special_action.get_description()

    class BlackoutCard:
        def __init__(self, 
                    primary_object: PrimaryObject,
                    short_circuit: ShortCircuit,
                    ability: Ability):
            
            self.primary_object = primary_object
            self.short_circuit = short_circuit
            self.ability = ability
        
        def get_primary_object(self) -> PrimaryObject:
            return self.primary_object

        def get_short_circuit(self) -> ShortCircuit:
            return self.short_circuit

        def get_ability(self) -> Ability:
            return self.ability

        def get_card_type(self) -> str:
            """Возвращает тип карты"""
            if self.primary_object:
                return "primary_object"
            elif self.short_circuit:
                return "short_circuit"
            elif self.ability:
                return "ability"
            return "unknown"
        
        def get_display_name(self) -> str:
            """Возвращает отображаемое имя карты"""
            if self.primary_object:
                return self.primary_object.get_display_name()
            elif self.short_circuit:
                return self.short_circuit.short_circuit_type.value
            elif self.ability:
                return self.ability.get_display_name()
            return "Неизвестная карта"

    class RowCardsInChain:
        def __init__(
            self, 
            primary_object: BlackoutCard = None,
            mpei_graduate: BlackoutCard = None,
            main_protection: BlackoutCard = None,
            backup_protection: BlackoutCard = None,
            second_backup_protection: BlackoutCard = None):
            self.primary_object = primary_object
            self.mpei_graduate = mpei_graduate
            self.main_protection = main_protection
            self.backup_protection = backup_protection
            self.second_backup_protection = second_backup_protection

        def get_primary_object(self) -> BlackoutCard:
            return self.primary_object

        def set_primary_object(self, primary_object):
            self.primary_object = primary_object

        def get_mpei_graduate(self) -> BlackoutCard:
            return self.mpei_graduate

        def set_mpei_graduate(self, mpei_graduate):
            self.mpei_graduate = mpei_graduate

        def get_main_protection(self) -> BlackoutCard:
            return self.main_protection

        def set_main_protection(self, main_protection):
            self.main_protection = main_protection

        def get_backup_protection(self) -> BlackoutCard:
            return self.backup_protection

        def set_backup_protection(self, backup_protection):
            self.backup_protection = backup_protection

        def get_second_backup_protection(self) -> BlackoutCard:
            return self.second_backup_protection

        def set_second_backup_protection(self, second_backup_protection):
            self.second_backup_protection = second_backup_protection

    class Chain:
        def __init__(self, is_ai_chain = False):
            self.station_row = RowCardsInChain()
            self.substation_row = RowCardsInChain()
            self.load_row = RowCardsInChain() 
            self.incomplete_chain_round = None
            self.is_ai_chain = is_ai_chain

        def get_is_ai_chain(self) -> bool:
            return self.is_ai_chain

        def try_destroy_chain(self):
            if not self.is_complete() and self.incomplete_chain_round is not None and (game.get_round() - self.incomplete_chain_round) >= 1:
                self.station_row.set_primary_object(None)
                self.station_row.set_mpei_graduate(None)
                self.station_row.set_main_protection(None)
                self.station_row.set_backup_protection(None)
                self.station_row.set_second_backup_protection(None)

                self.substation_row.set_primary_object(None)
                self.substation_row.set_mpei_graduate(None)
                self.substation_row.set_main_protection(None)
                self.substation_row.set_backup_protection(None)
                self.substation_row.set_second_backup_protection(None)

                self.load_row.set_primary_object(None)
                self.load_row.set_mpei_graduate(None)
                self.load_row.set_main_protection(None)
                self.load_row.set_backup_protection(None)
                self.load_row.set_second_backup_protection(None)

                self.set_incomplete_chain_round(None)


        def get_incomplete_chain_round(self):
            return self.incomplete_chain_round

        def set_incomplete_chain_round(self, incomplete_chain_round):
            self.incomplete_chain_round = incomplete_chain_round

        def get_station_row(self) -> RowCardsInChain:
            return self.station_row

        def get_substation_row(self) -> RowCardsInChain:
            return self.substation_row

        def get_load_row(self) -> RowCardsInChain:
            return self.load_row

        def is_station_slot_free(self) -> bool:
            return self.station_row.get_primary_object() is None

        def is_substation_slot_free(self) -> bool:
            return self.substation_row.get_primary_object() is None

        def is_load_slot_free(self) -> bool:
            return self.load_row.get_primary_object() is None

        def can_build_station(self, card: BlackoutCard) -> bool:
            return card.get_primary_object().get_primary_object_type() == PrimaryObjectType.STATION and self.is_station_slot_free()

        def can_build_substation(self, card: BlackoutCard) -> bool:
            return card.get_primary_object().get_primary_object_type() == PrimaryObjectType.SUBSTATION and self.is_substation_slot_free()

        def can_build_load(self, card: BlackoutCard) -> bool:
            return (card.get_primary_object().get_primary_object_type() == PrimaryObjectType.LOAD and self.is_load_slot_free())

        def can_build_main_protection_for_station(self, card: BlackoutCard) -> bool:
            if card.get_ability().get_protection() is None:
                return False
            return ((card.get_ability().get_protection().get_protection_type() == ProtectionType.MAIN or 
                    card.get_ability().get_protection().get_protection_type() == ProtectionType.RZA_PROTECTION) and 
                        self.is_station_slot_free() == False and 
                        self.get_station_row().get_main_protection() is None)

        def can_build_main_protection_for_substation(self, card: BlackoutCard) -> bool:
            if card.get_ability().get_protection() is None:
                return False
            return ((card.get_ability().get_protection().get_protection_type() == ProtectionType.MAIN or 
                    card.get_ability().get_protection().get_protection_type() == ProtectionType.RZA_PROTECTION) and 
                        self.is_substation_slot_free() == False and 
                        self.get_substation_row().get_main_protection() is None)

        def can_build_main_protection_for_load(self, card: BlackoutCard) -> bool:
            if card.get_ability().get_protection() is None:
                return False
            return ((card.get_ability().get_protection().get_protection_type() == ProtectionType.MAIN or 
                    card.get_ability().get_protection().get_protection_type() == ProtectionType.RZA_PROTECTION) and 
                        self.is_load_slot_free() == False and 
                        self.get_load_row().get_main_protection() is None)

        def can_build_backup_protection_for_station(self, card: BlackoutCard) -> bool:
            if card.get_ability().get_protection() is None:
                return False
            return ((card.get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_MF or 
                    card.get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_GROUND or 
                    card.get_ability().get_protection().get_protection_type() == ProtectionType.RZA_PROTECTION) and 
                        self.is_station_slot_free() == False and 
                        self.get_station_row().get_backup_protection() is None)

        def can_build_backup_protection_for_substation(self, card: BlackoutCard) -> bool:
            if card.get_ability().get_protection() is None:
                return False
            return ((card.get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_MF or 
                    card.get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_GROUND or 
                    card.get_ability().get_protection().get_protection_type() == ProtectionType.RZA_PROTECTION) and 
                        self.is_substation_slot_free() == False and 
                        self.get_substation_row().get_backup_protection() is None)

        def can_build_backup_protection_for_load(self, card: BlackoutCard) -> bool:
            if card.get_ability().get_protection() is None:
                return False
            return ((card.get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_MF or 
                    card.get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_GROUND or 
                    card.get_ability().get_protection().get_protection_type() == ProtectionType.RZA_PROTECTION) and 
                        self.is_load_slot_free() == False and 
                        self.get_load_row().get_backup_protection() is None)

        def can_build_second_backup_protection_for_station(self, card: BlackoutCard) -> bool:
            if card.get_ability().get_protection() is None:
                return False
            return ((card.get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_MF or 
                    card.get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_GROUND or 
                    card.get_ability().get_protection().get_protection_type() == ProtectionType.RZA_PROTECTION) and 
                        self.is_station_slot_free() == False and 
                        self.get_station_row().get_second_backup_protection() is None)

        def can_build_second_backup_protection_for_substation(self, card: BlackoutCard) -> bool:
            if card.get_ability().get_protection() is None:
                return False
            return ((card.get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_MF or 
                    card.get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_GROUND or 
                    card.get_ability().get_protection().get_protection_type() == ProtectionType.RZA_PROTECTION) and 
                        self.is_substation_slot_free() == False and 
                        self.get_substation_row().get_second_backup_protection() is None)

        def can_build_second_backup_protection_for_load(self, card: BlackoutCard) -> bool:
            if card.get_ability().get_protection() is None:
                return False
            return ((card.get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_MF or 
                    card.get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_GROUND or 
                    card.get_ability().get_protection().get_protection_type() == ProtectionType.RZA_PROTECTION) and 
                        self.is_load_slot_free() == False and 
                        self.get_load_row().get_second_backup_protection() is None)

        def can_use_mpei_graduate_for_station(self, card: BlackoutCard) -> bool:
            if card.get_ability().get_special_action() is None:
                return False
            return (card.get_ability().get_special_action().get_special_ability_type() == SpecialAbilityType.MPEI_GRADUATE and 
                        self.is_station_slot_free() == False and 
                        self.get_station_row().get_mpei_graduate() is None)

        def can_use_mpei_graduate_for_substation(self, card: BlackoutCard) -> bool:
            if card.get_ability().get_special_action() is None:
                return False
            return (card.get_ability().get_special_action().get_special_ability_type() == SpecialAbilityType.MPEI_GRADUATE and 
                        self.is_substation_slot_free() == False and 
                        self.get_substation_row().get_mpei_graduate() is None)

        def can_use_mpei_graduate_for_load(self, card: BlackoutCard) -> bool:
            if card.get_ability().get_special_action() is None:
                return False
            return (card.get_ability().get_special_action().get_special_ability_type() == SpecialAbilityType.MPEI_GRADUATE and 
                        self.is_load_slot_free() == False and 
                        self.get_load_row().get_mpei_graduate() is None)

        def can_use_double_set(self, card: BlackoutCard) -> bool:
            if card.get_ability().get_special_action() is None:
                return False
            return (card.get_ability().get_special_action().get_special_ability_type() == SpecialAbilityType.DOUBLE_SET and 
                        (self.is_station_slot_free() == False or self.is_substation_slot_free() == False or self.is_load_slot_free() == False) and 
                        ((self.get_station_row().get_main_protection() is not None or
                        self.get_station_row().get_backup_protection() is not None or
                        self.get_station_row().get_second_backup_protection() is not None) or
                        (self.get_substation_row().get_main_protection() is not None or
                        self.get_substation_row().get_backup_protection() is not None or
                        self.get_substation_row().get_second_backup_protection() is not None) or
                        (self.get_load_row().get_main_protection() is not None or
                        self.get_load_row().get_backup_protection() is not None or
                        self.get_load_row().get_second_backup_protection() is not None)))

        def is_can_use_card_on_chain(self, card: BlackoutCard) -> bool:
            can_build_primary_object_in_chain = self.can_build_station(card) or self.can_build_substation(card) or self.can_build_load(card)
            return (can_build_primary_object_in_chain or 
                    self.can_build_main_protection_for_station(card) or 
                    self.can_build_main_protection_for_substation(card) or 
                    self.can_build_main_protection_for_load(card) or
                    self.can_build_backup_protection_for_station(card) or
                    self.can_build_backup_protection_for_substation(card) or
                    self.can_build_backup_protection_for_load(card) or
                    self.can_build_second_backup_protection_for_station(card) or
                    self.can_build_second_backup_protection_for_substation(card) or
                    self.can_build_second_backup_protection_for_load(card) or
                    self.can_use_mpei_graduate_for_station(card) or
                    self.can_use_mpei_graduate_for_substation(card) or
                    self.can_use_mpei_graduate_for_load(card) or
                    self.can_use_double_set(card))

        def can_attack_station_primary_object(self, card: BlackoutCard) -> bool:
            return (self.get_station_row().get_primary_object() is not None and
                    ((card.get_short_circuit().get_short_circuit_type() == ShortCircuitType.MF and
                    self.get_station_row().get_primary_object().get_primary_object().get_mf_protection_number() <= 0) or
                    (card.get_short_circuit().get_short_circuit_type() == ShortCircuitType.GROUND and 
                    self.get_station_row().get_primary_object().get_primary_object().get_ground_protection_number() <= 0)))

        def can_attack_substation_primary_object(self, card: BlackoutCard) -> bool:
            return (self.get_substation_row().get_primary_object() is not None and
                    ((card.get_short_circuit().get_short_circuit_type() == ShortCircuitType.MF and 
                    self.get_substation_row().get_primary_object().get_primary_object().get_mf_protection_number() <= 0) or
                    (card.get_short_circuit().get_short_circuit_type() == ShortCircuitType.GROUND and 
                    self.get_substation_row().get_primary_object().get_primary_object().get_ground_protection_number() <= 0)))

        def can_attack_load_primary_object(self, card: BlackoutCard) -> bool:
            return (self.get_load_row().get_primary_object() is not None and
                    ((card.get_short_circuit().get_short_circuit_type() == ShortCircuitType.MF and 
                    self.get_load_row().get_primary_object().get_primary_object().get_mf_protection_number() <= 0) or
                    (card.get_short_circuit().get_short_circuit_type() == ShortCircuitType.GROUND and 
                    self.get_load_row().get_primary_object().get_primary_object().get_ground_protection_number() <= 0)))

        def is_can_use_SC_card_on_chain(self, card: BlackoutCard) -> bool:
            return (self.can_attack_station_primary_object(card) or self.can_attack_substation_primary_object(card) or self.can_attack_load_primary_object(card))

        def can_attack_protection(self, protection) -> bool:
            return protection is not None and protection.get_ability().get_protection().get_protection_effect_number() > 0

        def can_attack_station_protections(self) -> bool:
            return (self.get_station_row().get_mpei_graduate() is None and 
                    (self.can_attack_protection(self.get_station_row().get_main_protection()) or
                    self.can_attack_protection(self.get_station_row().get_backup_protection()) or 
                    self.can_attack_protection(self.get_station_row().get_second_backup_protection())))

        def can_attack_substation_protections(self) -> bool:
            return (self.get_substation_row().get_mpei_graduate() is None and 
                    (self.can_attack_protection(self.get_substation_row().get_main_protection()) or
                    self.can_attack_protection(self.get_substation_row().get_backup_protection()) or 
                    self.can_attack_protection(self.get_substation_row().get_second_backup_protection())))
        
        def can_attack_load_protections(self) -> bool:
            return (self.get_load_row().get_mpei_graduate() is None and 
                    (self.can_attack_protection(self.get_load_row().get_main_protection()) or
                    self.can_attack_protection(self.get_load_row().get_backup_protection()) or 
                    self.can_attack_protection(self.get_load_row().get_second_backup_protection())))
     
        def is_mpei_graduate_on_station_row(self) -> bool:
            return self.get_station_row().get_mpei_graduate() is not None

        def is_mpei_graduate_on_substation_row(self) -> bool:
            return self.get_substation_row().get_mpei_graduate() is not None

        def is_mpei_graduate_on_load_row(self) -> bool:
            return self.get_load_row().get_mpei_graduate() is not None

        def is_can_use_attack_ability_card_on_chain(self, card: BlackoutCard) -> bool:
            if card.get_ability().get_special_action() is not None:
                if ((card.get_ability().get_special_action().get_special_ability_type() == SpecialAbilityType.CYBER_ATTACK or
                card.get_ability().get_special_action().get_special_ability_type() == SpecialAbilityType.SETTING_ERROR) and 
                (self.can_attack_station_protections() or self.can_attack_substation_protections() or self.can_attack_load_protections())):
                    return True
                else:
                    return (card.get_ability().get_special_action().get_special_ability_type() == SpecialAbilityType.DREAM_JOB and
                (self.is_mpei_graduate_on_station_row() or self.is_mpei_graduate_on_substation_row() or self.is_mpei_graduate_on_load_row()))
            else: 
                return False

        def is_complete(self) -> bool:
            return self.station_row.get_primary_object() != None and self.substation_row.get_primary_object() != None and self.load_row.get_primary_object() != None

    class Player:
        def __init__(self, name: str):
            self.name = name
            self.hand = []
            self.chain = []
            self.score = 0
            self.is_ai = name != "Вы"
            self.empty_chain_round = None
            
        def draw_cards(self, card):
            self.hand.append(card)

        def get_chain(self):
            return self.chain

    def create_blackout_cards(primary_object_type: PrimaryObjectType, name: str):
        blackout_cards = [
            create_blackout_card(
                primary_object_type = primary_object_type,
                short_circuit = ShortCircuit(ShortCircuitType.MF),
                protection = None,
                special_ability_type = SpecialAbilityType.MPEI_GRADUATE,
                object_name = name,
                is_special_primary_object_type = False
            ),
            create_blackout_card(
                primary_object_type = primary_object_type,
                short_circuit = ShortCircuit(ShortCircuitType.GROUND),
                protection = None,
                special_ability_type = SpecialAbilityType.DOUBLE_SET,
                object_name = name,
                is_special_primary_object_type = False
            ),
            create_blackout_card(
                primary_object_type = primary_object_type,
                short_circuit = ShortCircuit(ShortCircuitType.MF),
                protection = None,
                special_ability_type = SpecialAbilityType.CYBER_ATTACK,
                object_name = name,
                is_special_primary_object_type = False
            ),
            create_blackout_card(
                primary_object_type = primary_object_type,
                short_circuit = ShortCircuit(ShortCircuitType.MF),
                protection = None,
                special_ability_type = SpecialAbilityType.CYBER_ATTACK,
                object_name = name,
                is_special_primary_object_type = False
            ),
            create_blackout_card(
                primary_object_type = primary_object_type,
                short_circuit = ShortCircuit(ShortCircuitType.GROUND),
                protection = Protection(ProtectionType.MAIN),
                special_ability_type = None,
                object_name = name,
                is_special_primary_object_type = False
            ),
            create_blackout_card(
                primary_object_type = primary_object_type,
                short_circuit = ShortCircuit(ShortCircuitType.MF),
                protection = Protection(ProtectionType.MAIN),
                special_ability_type = None,
                object_name = name,
                is_special_primary_object_type = False
            ),
            create_blackout_card(
                primary_object_type = primary_object_type,
                short_circuit = ShortCircuit(ShortCircuitType.MF),
                protection = None,
                special_ability_type = SpecialAbilityType.SETTING_ERROR,
                object_name = name,
                is_special_primary_object_type = False
            ),
            create_blackout_card(
                primary_object_type = primary_object_type,
                short_circuit = ShortCircuit(ShortCircuitType.GROUND),
                protection = None,
                special_ability_type = SpecialAbilityType.SETTING_ERROR,
                object_name = name,
                is_special_primary_object_type = False
            ),
            create_blackout_card(
                primary_object_type = primary_object_type,
                short_circuit = ShortCircuit(ShortCircuitType.GROUND),
                protection = None,
                special_ability_type = SpecialAbilityType.DREAM_JOB,
                object_name = name,
                is_special_primary_object_type = False
            ),
            create_blackout_card(
                primary_object_type = primary_object_type,
                short_circuit = ShortCircuit(ShortCircuitType.GROUND),
                protection = Protection(ProtectionType.BACKUP_GROUND),
                special_ability_type = None,
                object_name = name,
                is_special_primary_object_type = False
            ),
            create_blackout_card(
                primary_object_type = primary_object_type,
                short_circuit = ShortCircuit(ShortCircuitType.MF),
                protection = Protection(ProtectionType.BACKUP_MF),
                special_ability_type = None,
                object_name = name,
                is_special_primary_object_type = False
            )
        ]
        # нет карты с комбинацией "нагрузка" и "защита кафедры РЗиАЭ"
        if primary_object_type is not PrimaryObjectType.LOAD:
            blackout_cards.append(
                create_blackout_card(
                primary_object_type = primary_object_type,
                short_circuit = ShortCircuit(ShortCircuitType.GROUND),
                protection = Protection(ProtectionType.RZA_PROTECTION),
                special_ability_type = None,
                object_name = name,
                is_special_primary_object_type = False
                )
            )
        return blackout_cards

    def create_special_blackout_cards():
        return [
            create_blackout_card(
                primary_object_type = PrimaryObjectType.LOAD,
                short_circuit = ShortCircuit(ShortCircuitType.GROUND),
                protection = Protection(ProtectionType.BACKUP_GROUND),
                special_ability_type = None,
                object_name = "6-obschezhitie",
                is_special_primary_object_type = True
            ),
            create_blackout_card(
                primary_object_type = PrimaryObjectType.LOAD,
                short_circuit = ShortCircuit(ShortCircuitType.MF),
                protection = Protection(ProtectionType.BACKUP_MF),
                special_ability_type = None,
                object_name = "14-obschezhitie",
                is_special_primary_object_type = True
            ),
            create_blackout_card(
                primary_object_type = PrimaryObjectType.LOAD,
                short_circuit = ShortCircuit(ShortCircuitType.GROUND),
                protection = Protection(ProtectionType.BACKUP_GROUND),
                special_ability_type = None,
                object_name = "18-obschezhitie",
                is_special_primary_object_type = True
            ),
            create_blackout_card(
                primary_object_type = PrimaryObjectType.STATION,
                short_circuit = ShortCircuit(ShortCircuitType.GROUND),
                protection = Protection(ProtectionType.BACKUP_GROUND),
                special_ability_type = None,
                object_name = "ges-2",
                is_special_primary_object_type = True
            ),
            create_blackout_card(
                primary_object_type = PrimaryObjectType.STATION,
                short_circuit = ShortCircuit(ShortCircuitType.GROUND),
                protection = Protection(ProtectionType.BACKUP_GROUND),
                special_ability_type = None,
                object_name = "zagorskaya-gaes",
                is_special_primary_object_type = True
            ),
            create_blackout_card(
                primary_object_type = PrimaryObjectType.STATION,
                short_circuit = ShortCircuit(ShortCircuitType.MF),
                protection = Protection(ProtectionType.BACKUP_MF),
                special_ability_type = None,
                object_name = "kashirskaya-gres",
                is_special_primary_object_type = True
            ),
            create_blackout_card(
                primary_object_type = PrimaryObjectType.LOAD,
                short_circuit = ShortCircuit(ShortCircuitType.MF),
                protection = Protection(ProtectionType.BACKUP_MF),
                special_ability_type = None,
                object_name = "mpei",
                is_special_primary_object_type = True
            ),
            create_blackout_card(
                primary_object_type = PrimaryObjectType.SUBSTATION,
                short_circuit = ShortCircuit(ShortCircuitType.GROUND),
                protection = Protection(ProtectionType.BACKUP_GROUND),
                special_ability_type = None,
                object_name = "ps-beskudnikovo",
                is_special_primary_object_type = True
            ),
            create_blackout_card(
                primary_object_type = PrimaryObjectType.SUBSTATION,
                short_circuit = ShortCircuit(ShortCircuitType.GROUND),
                protection = Protection(ProtectionType.BACKUP_GROUND),
                special_ability_type = None,
                object_name = "ps-kaskadnaya",
                is_special_primary_object_type = True
            ),
            create_blackout_card(
                primary_object_type = PrimaryObjectType.SUBSTATION,
                short_circuit = ShortCircuit(ShortCircuitType.MF),
                protection = Protection(ProtectionType.BACKUP_MF),
                special_ability_type = None,
                object_name = "ps-lefortovo",
                is_special_primary_object_type = True
            ),
            create_blackout_card(
                primary_object_type = PrimaryObjectType.SUBSTATION,
                short_circuit = ShortCircuit(ShortCircuitType.GROUND),
                protection = Protection(ProtectionType.BACKUP_GROUND),
                special_ability_type = None,
                object_name = "ps-ochakovo",
                is_special_primary_object_type = True
            ),
            create_blackout_card(
                primary_object_type = PrimaryObjectType.LOAD,
                short_circuit = ShortCircuit(ShortCircuitType.GROUND),
                protection = Protection(ProtectionType.BACKUP_GROUND),
                special_ability_type = None,
                object_name = "sinichka",
                is_special_primary_object_type = True
            ),
            create_blackout_card(
                primary_object_type = PrimaryObjectType.LOAD,
                short_circuit = ShortCircuit(ShortCircuitType.MF),
                protection = Protection(ProtectionType.BACKUP_MF),
                special_ability_type = None,
                object_name = "stadion-mpei",
                is_special_primary_object_type = True
            ),
            create_blackout_card(
                primary_object_type = PrimaryObjectType.STATION,
                short_circuit = ShortCircuit(ShortCircuitType.MF),
                protection = Protection(ProtectionType.BACKUP_MF),
                special_ability_type = None,
                object_name = "tets-11",
                is_special_primary_object_type = True
            ),
            create_blackout_card(
                primary_object_type = PrimaryObjectType.STATION,
                short_circuit = ShortCircuit(ShortCircuitType.MF),
                protection = Protection(ProtectionType.BACKUP_MF),
                special_ability_type = None,
                object_name = "tets-mpei",
                is_special_primary_object_type = True
            )
        ]

    def create_blackout_card(
        primary_object_type: PrimaryObjectType,
        short_circuit: ShortCircuit,
        protection: Protection = None,
        special_ability_type: SpecialAbilityType = None,
        object_name: str = "undefined name",
        is_special_primary_object_type: bool = False
    ) -> BlackoutCard:
        primary_object = None
        ability = None
        
        primary_object = PrimaryObject(
            type=primary_object_type,
            name=object_name,
            is_special_primary_object_type=is_special_primary_object_type
        )
        
        if protection is not None:
            ability = Ability(
                protection=protection,
                special_action=None  # Явно указываем None
            )
        
        # Создаем спецкарту
        elif special_ability_type is not None:
            ability = Ability(
                protection=None,  # Явно указываем None
                special_action=SpecialAbility(special_ability_type)
            )
        
        # Создаем BlackoutCard со всеми атрибутами
        return BlackoutCard(
            primary_object=primary_object,
            short_circuit=short_circuit,
            ability=ability
        )

    class Game:
        def __init__(self, player_names: List[str]):
            self.players = [Player(name) for name in player_names]
            self.deck = []
            self.current_player_idx = 0
            self.round = 1
            self.game_finished = False

        def get_round(self):
            return self.round

        def get_last_card_from_deck_and_remove(self) -> BlackoutCard:
            return self.deck.pop()

        def update_deck(self):
            load_cards_1 = create_blackout_cards(PrimaryObjectType.LOAD, "load")
            substation_cards_1 = create_blackout_cards(PrimaryObjectType.SUBSTATION, "substation")
            station_cards_1 = create_blackout_cards(PrimaryObjectType.STATION, "station")
            load_cards_2 = create_blackout_cards(PrimaryObjectType.LOAD, "load")
            substation_cards_2 = create_blackout_cards(PrimaryObjectType.SUBSTATION, "substation")
            station_cards_2 = create_blackout_cards(PrimaryObjectType.STATION, "station")

            cards = load_cards_1 + substation_cards_1 + station_cards_1 + load_cards_2 + substation_cards_2 + station_cards_2

            random.shuffle(cards)
            for obj in cards:
                self.deck.extend([obj] * 1)

        def create_deck(self) -> List[BlackoutCard]:
            deck = []
            # Создание карт

            special_cards = create_special_blackout_cards()
            load_cards_1 = create_blackout_cards(PrimaryObjectType.LOAD, "load")
            substation_cards_1 = create_blackout_cards(PrimaryObjectType.SUBSTATION, "substation")
            station_cards_1 = create_blackout_cards(PrimaryObjectType.STATION, "station")
            load_cards_2 = create_blackout_cards(PrimaryObjectType.LOAD, "load")
            substation_cards_2 = create_blackout_cards(PrimaryObjectType.SUBSTATION, "substation")
            station_cards_2 = create_blackout_cards(PrimaryObjectType.STATION, "station")

            cards = load_cards_1 + substation_cards_1 + station_cards_1 + load_cards_2 + substation_cards_2 + station_cards_2
            
            for obj in cards:
            #     deck.extend([create_blackout_card(
            #     primary_object_type = PrimaryObjectType.LOAD,
            #     short_circuit = ShortCircuit(ShortCircuitType.GROUND),
            #     protection = None,
            #     special_ability_type = SpecialAbilityType.DOUBLE_SET,
            #     object_name = "load",
            #     is_special_primary_object_type = False
            # )] * 4)
                
                deck.extend([obj] * 1)

            for obj in special_cards:
                deck.extend([obj] * 1)

            # Вспомогательная функция для поиска и перемещения
            def move_card_to_position(deck, target_type, position_from_end):
                for i, card in enumerate(deck):
                    if getattr(card.primary_object, "type", None) == target_type:
                        # Перемещаем карту в нужную позицию
                        target_index = len(deck) - position_from_end
                        deck[i], deck[target_index] = deck[target_index], deck[i]
                        break
                return deck

            random.shuffle(deck)

            # Переставляем нужные карты
            move_card_to_position(deck, PrimaryObjectType.LOAD, 1)        # 1-й с конца
            move_card_to_position(deck, PrimaryObjectType.SUBSTATION, 2)  # 2-й с конца
            move_card_to_position(deck, PrimaryObjectType.STATION, 3)     # 3-й с конца

            move_card_to_position(deck, PrimaryObjectType.LOAD, 6)        # 6-й с конца
            move_card_to_position(deck, PrimaryObjectType.SUBSTATION, 7)  # 7-й с конца
            move_card_to_position(deck, PrimaryObjectType.STATION, 8)     # 8-й с конца

            return deck

        def increace_round(self):
            self.round += 1
                
        def calculate_final_scores(self):
            for player in self.players:
                for chain in player.chain:
                    if chain.get_station_row().get_primary_object() is not None:
                        player.score += 1
                        if chain.get_station_row().get_primary_object().get_primary_object().is_special_primary_object_type:
                            player.score += 1
                    if chain.get_substation_row().get_primary_object() is not None:
                        player.score += 1
                        if chain.get_substation_row().get_primary_object().get_primary_object().is_special_primary_object_type:
                            player.score += 1
                    if chain.get_load_row().get_primary_object() is not None:
                        player.score += 1
                        if chain.get_load_row().get_primary_object().get_primary_object().is_special_primary_object_type:
                            player.score += 1

# Основной лейбл игры
label blackout_game(is_starting_from_main_menu, name_of_opponent = "Соперник"):
    $ start_blackout_from_main_menu = is_starting_from_main_menu
    call setup_music_loop from _call_setup_music_loop
    play music music_loop

    if not start_blackout_from_main_menu:
        $ blackout_opponent_name = name_of_opponent

    scene bg blackout_game_field with Fade(0.2, 0.3, 0.5)
    window hide
    pause 0.4

    $ config.has_autosave = False 
    $ config.autosave_on_quit = False
    
    $ init_blackout_game() 
       
    show screen game_chains()

    show screen blackout_game_interface
    # Основной игровой цикл
    while not game_finished:
        if not is_attack_phase:
            if game.round >= 12:
                $ game_finished = True
            else:
                python:
                    for i, player in enumerate(game.players):
                        if (sum(chain.is_complete() for chain in player.chain) > 0):
                            player.empty_chain_round = None
                            player.score += sum(chain.is_complete() for chain in player.chain) * 0.5
                        elif player.empty_chain_round is None and (sum(chain.is_complete() for chain in player.chain) == 0):
                            player.empty_chain_round = game.round
                        if player.empty_chain_round is not None and (game.round - player.empty_chain_round) >= 3:
                            game_finished = True
                        
            if not game_finished:
                call deal_cards_animation from _call_deal_cards_animation
                python:
                    for player in game.players:
                        for chain in player.chain:
                            refresh_protection_effect_numbers(chain)
        else:
            python:
                for i, player in enumerate(game.players):
                    if (sum(chain.is_complete() for chain in player.chain) > 0):
                        player.empty_chain_round = None

        if not game_finished:
            $ game.current_player_idx = 0
            $ renpy.restart_interaction()
            
            call player_turn from _call_player_turn
            $ game.current_player_idx = 1
            $ renpy.restart_interaction()
            call ai_turn from _call_ai_turn
            
            $ is_attack_phase = not is_attack_phase
            
            python:
                if not is_attack_phase:
                    for i, player in enumerate(game.players):
                        for i2, chain in enumerate(player.chain):
                            if (not chain.is_complete() and 
                            not (chain.get_station_row().get_primary_object() == None and chain.get_substation_row().get_primary_object() == None and chain.get_load_row().get_primary_object() == None)):
                                if chain.get_incomplete_chain_round() is None:
                                    chain.set_incomplete_chain_round(game.get_round())
                                elif (game.get_round() - chain.get_incomplete_chain_round()) >= 1:
                                    chain.try_destroy_chain()
                            else:
                                chain.set_incomplete_chain_round(None)
                    game.increace_round()
                else:
                    for i, player in enumerate(game.players):
                        for i2, chain in enumerate(player.chain):
                            if chain.is_complete():
                                chain.set_incomplete_chain_round(None)
                
    $ game.calculate_final_scores()

    stop music fadeout 1.5
    # Проверка, что не было ни одной цепочки в течение трех раундов
    if (game.players[0].empty_chain_round is not None and game.round - game.players[0].empty_chain_round) >= 3:
        play sound blackout_lose
        show screen end_game_image("end_game_lose")
        $ renpy.pause(7, hard=True)
        $ renpy.hide_screen("blackout_game_interface")
        $ renpy.hide_screen("game_chains")
        $ renpy.hide_screen("end_game_image")
        scene black with fade
        if name_of_opponent == "Соперник":
            $ renpy.full_restart()
        elif name_of_opponent == "Макс":
            jump blackout_maks_win
        elif name_of_opponent == "Карина":
            jump blackout_karina_win
    elif (game.players[1].empty_chain_round is not None and game.round - game.players[1].empty_chain_round) >= 3:
        play sound blackout_win
        show screen end_game_image("end_game_win")
        $ renpy.pause(7, hard=True)
        $ renpy.hide_screen("blackout_game_interface")
        $ renpy.hide_screen("game_chains")
        $ renpy.hide_screen("end_game_image")
        scene black with fade
        if name_of_opponent == "Соперник":
            $ renpy.full_restart()
        elif name_of_opponent == "Макс":
            jump blackout_maks_lose
        elif name_of_opponent == "Карина":
            jump blackout_karina_lose

    # Проверка очков
    if game.players[0].score > game.players[1].score:
        play sound blackout_win
        show screen end_game_image("end_game_win")
        $ renpy.pause(7, hard=True)
        $ renpy.hide_screen("blackout_game_interface")
        $ renpy.hide_screen("game_chains")
        $ renpy.hide_screen("end_game_image")
        scene black with fade
        if name_of_opponent == "Соперник":
            $ renpy.full_restart()
        elif name_of_opponent == "Макс":
            jump blackout_maks_lose
        elif name_of_opponent == "Карина":
            jump blackout_karina_lose
    elif game.players[0].score < game.players[1].score:
        play sound blackout_lose
        show screen end_game_image("end_game_lose")
        $ renpy.pause(7, hard=True)
        $ renpy.hide_screen("blackout_game_interface")
        $ renpy.hide_screen("game_chains")
        $ renpy.hide_screen("end_game_image")
        scene black with fade
        if name_of_opponent == "Соперник":
            $ renpy.full_restart()
        elif name_of_opponent == "Макс":
            jump blackout_maks_win
        elif name_of_opponent == "Карина":
            jump blackout_karina_win
    elif game.players[0].score == game.players[1].score:
        play sound blackout_draw
        show screen end_game_image("end_game_draw")
        $ renpy.pause(7, hard=True)
        $ renpy.hide_screen("blackout_game_interface")
        $ renpy.hide_screen("game_chains")
        $ renpy.hide_screen("end_game_image")
        scene black with fade
        if name_of_opponent == "Соперник":
            $ renpy.full_restart()
        elif name_of_opponent == "Макс":
            jump blackout_maks_draw
        elif name_of_opponent == "Карина":
            jump blackout_karina_draw
    
# Анимация раздачи карт (раздача карт)
label deal_cards_animation:        
    # Анимация раздачи карт игроку
    $ human_player = next((player for player in game.players if not player.is_ai), None)
    $ player_cards_to_deal = 5 - len(human_player.hand) + sum(chain.is_complete() for chain in human_player.get_chain())
    $ card_delay = 0.3

    # Анимация появления карт у игрока
    python:
        for i in range(player_cards_to_deal):
            if len(game.deck) > 0:
                card_from_deck = game.get_last_card_from_deck_and_remove()
                human_player.draw_cards(card_from_deck)
                renpy.show_screen("card_deal_animation", card=card_from_deck, card_index=i, is_player=True)
                renpy.play("audio/sounds/card_take.flac", channel="sound")
                renpy.pause(card_delay)
                update_player_hand(is_ai = False, is_card_adding = True)

    # Анимация раздачи карт сопернику
    $ ai_player = next((player for player in game.players if player.is_ai), None)
    $ ai_cards_to_deal = 5 - len(ai_player.hand) + sum(chain.is_complete() for chain in ai_player.get_chain())

    python:
        for i in range(ai_cards_to_deal):
            if len(game.deck) > 0:
                card_from_deck = game.get_last_card_from_deck_and_remove()
                ai_player.draw_cards(card_from_deck)
                
                renpy.play("audio/sounds/card_take.flac", channel="sound")
                renpy.show_screen("card_deal_animation", card=card_from_deck, card_index=i, is_player=False)
                renpy.pause(card_delay)
                update_player_hand(is_ai = True, is_card_adding = True)

    if len(game.deck) < 20:
        $ game.update_deck()

    return

# Экран для анимации раздачи карт
screen card_deal_animation(card, card_index, is_player=True):
    zorder 100
    
    timer 0.6 action Hide("card_deal_animation")

    if is_player:
        # Анимация для карт игрока (снизу вверх)
        $ target_x = 550 + (card_index * 120)
        $ target_y = 950

        frame:
            background None  # Убираем фон
            xpadding 0       # Убираем внутренние отступы
            ypadding 0  
            at transform:
                xpos 0.02  # Центр экрана
                ypos 0.35  # Ниже экрана
                linear 0.3 xpos target_x ypos target_y

            vbox:
                # Определяем путь к изображению на основе комбинации enum
                $ card_image = get_backcard_image(card)
                
                # Показываем изображение карты
                image card_image:
                    size (200, 300)  # Размер карточки
    else:
        # Анимация для карт соперника (сверху вниз)
        $ target_x = 550 + (card_index * 120)
        $ target_y = -0.23
        frame:
            background None  # Убираем фон
            xpadding 0       # Убираем внутренние отступы
            ypadding 0  
            at transform:
                xpos 0.02  # Центр экрана
                ypos 0.35  # Ниже экрана
                linear 0.3 xpos target_x ypos target_y

            vbox:
                # Определяем путь к изображению на основе комбинации enum
                $ card_image = get_backcard_image(card)
                
                # Показываем изображение карты
                image card_image:
                    size (200, 300)  # Размер карточки

screen phase_overlay(image_name):
    zorder 100
    add image_name at phase_animation

transform phase_animation:
    zoom 0.2
    xalign 0.5
    yalign 0.5
    alpha 0.0
    linear 0.5 alpha 1.0
    pause 1.0
    linear 0.5 alpha 0.0

screen end_game_image(image_name):
    zorder 100
    add image_name at end_game_image_animation

transform end_game_image_animation:
    xalign 0.5
    yalign 0.5
    alpha 0.0
    linear 0.5 alpha 1.0

# Ход игрока
label player_turn:    
    $ global turn_finished
    $ turn_finished = False

    if is_attack_phase:
        call screen phase_overlay("attack_phase_image")
    else:
        call screen phase_overlay("building_phase_image")
        
    while not turn_finished:
        $ result = ui.interact()
    
    return

# Ход ИИ
label ai_turn:
    if is_attack_phase:
        $ ai_make_move_on_attack_phase()
    else:
        $ ai_make_move_on_build_phase()
    return

# Экран интерфейса 
screen blackout_game_interface():
    zorder 400
    
    # Отображение контейнера колоды
    frame:
        background None  # Убираем фон
        xpadding 0       # Убираем внутренние отступы
        ypadding 0  
        at transform:
            xpos 0.0075
            ypos 0.328

        vbox:
            image "blackout/empty_deck.webp":
                size (249, 350)  # Размер колоды

    # Отображение колоды
    if len(game.deck) > 0:
        frame:
            background None  # Убираем фон
            xpadding 0       # Убираем внутренние отступы
            ypadding 0  
            at transform:
                xpos 0.02
                ypos 0.35

            vbox:
                # Определяем путь к изображению на основе комбинации enum
                $ card_image = get_backcard_image(game.deck[len(game.deck) - 1])
                
                # Показываем изображение карты
                image card_image:
                    size (200, 300)  # Размер карточки

    # Отображение место для сброса карты
    frame:
        background Frame(
            "images/blackout/selected_place_for_card_removing.png" if selected_card_index != -1 
            else "images/blackout/place_for_card_removing.png", 
            tile=False
        )
        xalign 0.98
        yalign 0.9
        xsize 190
        ysize 260
        
        if selected_card_index != -1:
            button:
                background None
                xsize 190
                ysize 260
                action [Function(remove_card)]

    # Отображение счета
    frame:
        background Frame("images/blackout/scores.webp", tile=False)
        xalign 0.994
        yalign 0.55
        xsize 240
        ysize 320

        vbox:
            xalign 0.5
            yalign 0.5
            spacing 10        # Расстояние между строками
            text "Очки:" size 36 bold True color "#FFFFFF"
            text "[blackout_opponent_name] [game.players[1].score]" size 20 bold True color "#FFFFFF"
            text "Вы [game.players[0].score]" size 20 bold True color "#FFFFFF"

    frame:
        background Frame("images/blackout/rounds.webp", tile=False)
        xalign 0.993
        yalign 0.115
        xsize 240
        ysize 175

        vbox:
            xalign 0.5
            yalign 0.5
            text "Раунд: [game.get_round()]" size 30 bold True color "#FFFFFF"
   
    # Кнопка завершения хода
    frame:
        background None  # Убираем фон
        xpadding 0       # Убираем внутренние отступы
        ypadding 0  
        at transform:
            xpos 0.87
            ypos 0.27

        vbox:   
            if game.current_player_idx == 0 and not game_finished:         
                if renpy.variant("touch"):
                    # Для мобильных: открываем по тапу
                    imagebutton:
                        idle "blackout/end_turn_button.webp"
                        at transform:
                            size (240, 120)  # Размер в трансформе
                        action [Function(end_player_turn)]
                else:
                    # Для ПК: открываем по наведению, закрываем по клику вне области
                    imagebutton:
                        idle "blackout/end_turn_button.webp"
                        hover "blackout/end_turn_button_hover.webp"
                        at transform:
                            size (240, 120)
                        action [Function(end_player_turn)]
            else:
                image "blackout/end_turn_button_off.webp":
                    size (240, 120)

    # Кнопка выхода
    frame:
        background None  # Убираем фон
        xpadding 0       # Убираем внутренние отступы
        ypadding 0  
        at transform:
            xpos 0.01
            ypos 0.15

        vbox:
            if renpy.variant("touch"):
                    # Для мобильных: открываем по тапу
                    imagebutton:
                        idle "blackout/exit_button.webp"
                        at transform:
                            size (240, 120)  # Размер в трансформе
                        action [Function(end_game)]
            else:
                # Для ПК: открываем по наведению, закрываем по клику вне области
                imagebutton:
                    idle "blackout/exit_button.webp"
                    hover "blackout/exit_button_hover.webp"
                    at transform:
                        size (240, 120)
                    action [Function(end_game)]  

    # Кнопка справки
    frame:
        background None  # Убираем фон
        xpadding 0       # Убираем внутренние отступы
        ypadding 0  
        at transform:
            xpos 0.03
            ypos 0.7

        vbox:            
            if renpy.variant("touch"):
                # Для мобильных: открываем по тапу
                imagebutton:
                    idle "blackout/help_button.webp"
                    at transform:
                        size (150, 150)  # Размер в трансформе
                    action ToggleVariable("show_help")
            else:
                # Для ПК: открываем по наведению, закрываем по клику вне области
                imagebutton:
                    idle "blackout/help_button.webp"
                    hover "blackout/help_button_hover.webp"
                    at transform:
                        size (150, 150)
                    action ToggleVariable("show_help")
    
    # Отображение карт игрока в руке
    if player_hand and not game_finished:
        fixed:
            xpos 450
            ypos 950
            
            $ card_spacing = 120
            $ start_x = 0
            
            for i, card in enumerate(player_hand):
                $ card_x = start_x + (i * card_spacing)
                $ is_hovered = (hovered_card_index == i)
                $ was_hovered = (previous_hovered_index == i)

                button:
                    xpos card_x
                    ypos 0
                    action [
                        If(selected_card_index == i, 
                            true=SetVariable("selected_card_index", -1),  # Если кликаем на уже выбранную - снимаем выделение
                            false=SetVariable("selected_card_index", i)   # Иначе выбираем эту карту
                        ),
                        Function(renpy.restart_interaction)  # Перерисовываем экран
                    ]
                    hovered [
                        SetVariable("hovered_card", card),
                        SetVariable("previous_hovered_index", hovered_card_index), 
                        SetVariable("hovered_card_index", i),
                        Function(renpy.restart_interaction)
                    ]
                    unhovered [
                        SetVariable("hovered_card", None),
                        SetVariable("hovered_card_index", -1),
                        Function(renpy.restart_interaction)
                    ]
                    
                    # Для мобильных: долгое нажатие
                    if renpy.variant("touch"):
                        timer 0.5 action [SetVariable("hovered_card", card), SetVariable("hovered_card_index", i), Function(renpy.restart_interaction)] repeat False

                    frame: 
                        background None  # Убираем фон
                        xpadding 0       # Убираем внутренние отступы
                        ypadding 0  

                        vbox:
                            $ card_image = get_card_image(card)
                            $ target_ypos = 0
                            if selected_card_index == i:
                                $ target_ypos = -20  # Базовая позиция выбранной карты
                                if was_hovered:
                                    $ target_ypos = -30  # Дополнительное смещение при was_hovered
                            if selected_card_index == i and selected_card_index != hovered_card_index:
                                # Карта выбрана - показываем frame с обводкой
                                frame:
                                    if is_hovered:
                                        # Выбранная карта + наведение
                                        padding (0,0,0,0)
                                        image card_image:
                                            at card_hovered
                                    elif was_hovered:
                                        # Выбранная карта + уход с наведения
                                        padding (0,0,0,0)
                                        image card_image:
                                            at card_return
                                            ypos target_ypos  # Динамическая позиция
                                    else:
                                        # Просто выбранная карта
                                        # xysize (210, 310)
                                        padding (0,0,0,0)
                                        ypos -30
                                        image card_image:
                                            size (200, 300)       
                            else:
                                # Карта не выбрана
                                if is_hovered:
                                    # Невыбранная карта + наведение
                                    image card_image:
                                        at card_hovered
                                elif was_hovered:
                                    # Невыбранная карта + уход с наведения
                                    image card_image:
                                        at card_return
                                        ypos target_ypos  # Для невыбранной будет 0
                                else:
                                    # Обычное состояние невыбранной карты
                                    image card_image:
                                        size (200, 300)

            # Область для описания карты (появляется только при наведении)
            if hovered_card is not None:
                frame:
                    xpos hovered_card_index * card_spacing - 240
                    ypos -300
                    xmaximum 250
                    background Frame(Solid("#3c95c9c0"), radius=50)
                    padding (10, 10)
                    at smooth_appear

                    vbox:
                        null height 5
                        text "[hovered_card.ability.get_description()]" size 22 color "#ffffff":
                            text_align 0.5
                            font "fonts/MultiroundPro.otf"
                              
    # Отображение карт соперника в руке
    if ai_hand and not game_finished:
        fixed:
            xpos 450
            ypos -0.23
            
            $ card_spacing = 120
            $ start_x = 0
            
            for i, card in enumerate(ai_hand):
                $ card_x = start_x + (i * card_spacing)
                frame:
                    background None  
                    xpadding 0       
                    ypadding 0  
                    xpos card_x
                    
                    vbox:
                        # Определяем путь к изображению на основе комбинации enum
                        $ card_image = get_backcard_image(card)
                        
                        # Показываем изображение карты
                        image card_image:
                            size (200, 300)  # Размер карточки
                            rotate 180

    # Окно справки
    if show_help and not game_finished:
        use help_overlay()

screen help_overlay():
    # Затемнение фона (закрывает по клику вне области)
    button:
        background Solid("#00000080")  # Полупрозрачный черный
        xfill True
        yfill True
        action SetVariable("show_help", False)
        
    # Текстовое окно
    frame:
        xalign 0.5
        yalign 0.5
        xmaximum 800
        ymaximum 600
        background Frame(Solid("#0000007c"), radius=15)
        padding (20, 20)
        
        vbox:
            spacing 10                
            # Область с прокруткой
            viewport:
                id "help_viewport"
                mousewheel True
                draggable True
                scrollbars "vertical"
                ysize 500
                
                vbox:
                    spacing 15
                    text "ЦЕЛЬ ИГРЫ" size 28 color "#ffffff" bold True font "fonts/MultiroundPro.otf"
                    null height 20
                    text "Построить свою энергосистему и развалить систему соперника.  " size 22 color "#ffffff"
                    null height 20
                    text "Правила" size 28 color "#ffffff" bold True font "fonts/MultiroundPro.otf"
                    null height 20
                    text "Для уничтожения первичного объекта (станции, подстанции или нагрузки) на него нужно сыграть карточку КЗ (короткого замыкания), при этом на объекте должна отсутствовать или быть выведена из работы защита от соответствующего вида КЗ."  size 22 color "#ffffff"
                    text "Игрок, успешно проведший КЗ, получает +1 балл в итоговый зачёт."  size 22 color "#ffffff" 
                    text "Если уничтоженный первичный объект являлся уникальным (ТЭЦ-11, Синичка и т.д.), то игрок получает дополнительно +1 балл."  size 22 color "#ffffff" 
                    text "Если на первичном объекте были установлены защиты и/или усилители, они уходят в отбой после уничтожения первичного объекта." size 22 color "#ffffff"
                    text "На следующий ход игрок может \"достроить\" поврежденную цепочку (станция-подстанция-нагрузка), добавив недостающий первичный объект. Элементы защиты и усилители нельзя заменять или сбрасывать." size 22 color "#ffffff"
                    text "Цепочка из первичных объектов может быть неполной не более двух раундов (раунд, в котором цепочка оказалась неполной, и следующий раунд), иначе она целиком уйдёт в отбой." size 22 color "#ffffff"
                    text "Если у игрока в течение трёх раундов нет ни одной действующей цепочки, то для этот игрок терпит поражение." size 22 color "#ffffff"
                    text "Собранные цепочки игрока на конец раунда дают ему +0.5 баллов." size 22 color "#ffffff"
                    null height 20
                    text "ПОРЯДОК ИГРЫ" size 28 color "#ffffff" bold True font "fonts/MultiroundPro.otf"
                    null height 20
                    text "Игроки получают на руки 5 карт" size 22 color "#ffffff"
                    text "За каждую целую цепочку из трёх первичных объектов на конец хода игрок получает +1 карту." size 22 color "#ffffff"
                    text "Общее количество карт на руках 5+ количество целых цепочек." size 22 color "#ffffff"
                    text "Первичные объекты могут быть выложены только полной цепочкой из трёх объектов." size 22 color "#ffffff"
                    null height 20
                    text "ФАЗА СТРОИТЕЛЬСТВА" size 24 color "#ffffff" bold True font "fonts/MultiroundPro.otf"
                    null height 20
                    text "Игроки могут разыграть рубашкой вверх карты, которые хотят использовать для постройки первичных объектов." size 22 color "#ffffff"
                    text "После размещения своих первичных объектов игроки могут разыграть на них карты защит или усилений (\"Выпускник МЭИ\"). Также карты усилений (\"Двойной комплект\") разыгрываются на выставленные защиты." size 22 color "#ffffff"
                    text "Помните, что цепочка из первичных объектов (станции, подстанции и нагрузки) может быть неполной не более двух раундов." size 22 color "#ffffff"
                    text "А также, в течение трёх раундов игрок должен иметь хотя бы одну действующую цепочку, иначе этот игрок потерпит поражение." size 22 color "#ffffff"
                    null height 20
                    text "ФАЗА АТАКИ" size 24 color "#ffffff" bold True font "fonts/MultiroundPro.otf"
                    null height 20
                    text "Игроки могут разыграть карты КЗ и спецспособностей из оставшихся на руках картах." size 22 color "#ffffff"
                    text "В конце фазы игроки получают на руки карты до количества 5+1 карту за каждую целую цепочку." size 22 color "#ffffff"
                    null height 20
                    text "КОНЕЦ ИГРЫ" size 24 color "#ffffff" bold True font "fonts/MultiroundPro.otf"
                    null height 20
                    text "Игра длится до окончания 12-го раунда." size 22 color "#ffffff"
                    text "На конец игры игрок за каждый оставшийся первичный объект в своей цепочке получает +1 балл." size 22 color "#ffffff"
                    text "Если оставшимся первичным объектом является уникальный объект (ТЭЦ-11, Синичка и т.д.), то игрок получает дополнительно +1 балл." size 22 color "#ffffff"
                    text "Побеждает тот игрок, который имеет на счету наибольшее количество очков." size 22 color "#ffffff"


# Игровое поле для размещения карт
screen game_chains():
    # Используем grid для аккуратного расположения
    grid 3 1:  # колонки, строки
        xpos 330
        ypos 575
        spacing 15
        
        
        for i, chain in enumerate(game.players[0].chain):
            $ current_card = game.players[0].hand[selected_card_index] if selected_card_index != -1 else None
            $ can_use_card_on_chain = chain.is_can_use_card_on_chain(current_card) if current_card is not None and not is_attack_phase else False
            $ bg_image = "images/blackout/chain_border_selected.webp" if can_use_card_on_chain and selected_card_index != -1 else "images/blackout/chain_border.webp"
            
            button:
                background Frame(bg_image, 415, 350)
                xsize 415
                ysize 350
                padding (0, 0)
                sensitive can_use_card_on_chain and selected_card_index != -1
                action [SetVariable("selected_chain_index", i), Show("zoomed_chain", chain=chain)]
                
                # Внутренний grid для карт
                grid 5 3: 
                    spacing 1
                    yalign 0.5  # Выравнивание по вертикали по центру
                    
                    # Строка станции
                    $ station_row = chain.get_station_row()
                    use display_rows_in_chain(station_row, "images/blackout/Cards/backcard_station.webp", False, chain)
                    
                    # Строка подстанции
                    $ substation_row = chain.get_substation_row()
                    use display_rows_in_chain(substation_row, "images/blackout/Cards/backcard_substation.webp", False, chain)
                    
                    # Строка нагрузки
                    $ load_row = chain.get_load_row()
                    use  display_rows_in_chain(load_row, "images/blackout/Cards/backcard_load.webp", False, chain)
    
    grid 3 1:  # колонки, строки
        xpos 330
        ypos 135
        spacing 15
        
        for i, chain in enumerate(game.players[1].chain):
            $ current_card = game.players[0].hand[selected_card_index] if selected_card_index != -1 else None
            $ can_use_attack_card_on_chain = chain.is_can_use_attack_ability_card_on_chain(current_card) if current_card is not None and is_attack_phase else False
            $ can_use_SC_card_on_chain = chain.is_can_use_SC_card_on_chain(current_card) if current_card is not None and is_attack_phase else False
            $ bg_image = "images/blackout/chain_border_selected.webp" if (can_use_attack_card_on_chain or can_use_SC_card_on_chain) and selected_card_index != -1 else "images/blackout/chain_border.webp"
            button:
                background Frame(bg_image, 415, 350)
                xsize 415
                ysize 350
                padding (0, 0)
                sensitive (can_use_attack_card_on_chain or can_use_SC_card_on_chain) and selected_card_index != -1
                action [SetVariable("selected_chain_index", i), Show("zoomed_chain", chain=chain)]
                
                # Внутренний grid для карт
                grid 5 3: 
                    spacing 1
                    yalign 0.5  # Выравнивание по вертикали по центру
                    
                    # Строка станции
                    $ station_row = chain.get_station_row()
                    use display_rows_in_chain(station_row, "images/blackout/Cards/backcard_station.webp", False, chain)
                    
                    # Строка подстанции
                    $ substation_row = chain.get_substation_row()
                    use display_rows_in_chain(substation_row, "images/blackout/Cards/backcard_substation.webp", False, chain)
                    
                    # Строка нагрузки
                    $ load_row = chain.get_load_row()
                    use  display_rows_in_chain(load_row, "images/blackout/Cards/backcard_load.webp", False, chain)

screen zoomed_chain(chain):
    zorder 1000
    modal True
    
    add Solid("#000000cd")

    button:
        xalign 1.0
        yalign 0.0
        xoffset -20
        yoffset 20
        background Frame("gui/close_button.webp", 10, 10)
        xsize 40
        ysize 40
        action Hide("zoomed_chain")
        text "X" align (0.5, 0.5) bold True

    grid 5 3 at truecenter: 
        spacing 50
        yalign 0.5  # Выравнивание по вертикали по центру
        
        # Строка станции
        $ station_row = chain.get_station_row()
        use display_rows_in_chain(station_row, "images/blackout/Cards/backcard_station.webp", True, chain)
        
        # Строка подстанции
        $ substation_row = chain.get_substation_row()
        use display_rows_in_chain(substation_row, "images/blackout/Cards/backcard_substation.webp", True, chain)
        
        # Строка нагрузки
        $ load_row = chain.get_load_row()
        use  display_rows_in_chain(load_row, "images/blackout/Cards/backcard_load.webp", True, chain)

screen display_rows_in_chain(row, backcard_image, zoomed, chain):
        for i, (row_method, card_path) in enumerate([
            (row.get_mpei_graduate(), "images/blackout/place_for_card_mpei_graduate.webp"),
            (row.get_main_protection(), "images/blackout/place_for_card_main_protection.webp"),
            (row.get_primary_object(), backcard_image),
            (row.get_backup_protection(), "images/blackout/place_for_card_backup_protection.webp"),
            (row.get_second_backup_protection(), "images/blackout/place_for_card_second_backup_protection.webp")
        ]):
            $ frame_width = 180 if zoomed else 80
            $ frame_height = 250 if zoomed else 80
            $ card_xsize = 160 if zoomed else 50
            $ card_ysize = 250 if zoomed else 80
            $ shield_xsize = 80 if zoomed else 25
            $ shield_ysize = 80 if zoomed else 25
            $ card_xsize_wide = 210 if zoomed else 70
            $ card_ysize_wide = 250 if zoomed else 80
            $ shield_text_size = 32 if zoomed else 18

            $ selected_player_card = game.players[0].hand[selected_card_index] if selected_card_index != -1 else None
        
            frame:
                background None
                xsize frame_width
                ysize frame_height
                padding (5, 0)
                xalign 0.5  # Центрирование по горизонтали
                yalign 0.5  # Центрирование по вертикали
                if row_method is None:
                    if card_path == "images/blackout/Cards/backcard_station.webp":
                        if ((not is_attack_phase and not chain.get_is_ai_chain()) and selected_player_card is not None and selected_player_card.get_primary_object().get_primary_object_type() == PrimaryObjectType.STATION):
                            imagebutton:
                                xalign 0.5
                                yalign 0.5
                                sensitive zoomed
                                idle Transform("images/blackout/selected_place_for_card_station.webp", size=(card_xsize, card_ysize))
                                action [
                                    Function(place_card_in_slot, row, i, chain),
                                    Hide("zoomed_chain")  
                                ]
                        else:
                            image "images/blackout/place_for_card_station.webp":
                                size (card_xsize, card_ysize)
                                xalign 0.5  
                                yalign 0.5
                    elif card_path == "images/blackout/Cards/backcard_substation.webp":
                        if ((not is_attack_phase and not chain.get_is_ai_chain()) and selected_player_card is not None and selected_player_card.get_primary_object().get_primary_object_type() == PrimaryObjectType.SUBSTATION):
                            imagebutton:
                                xalign 0.5
                                yalign 0.5
                                sensitive zoomed
                                idle Transform("images/blackout/selected_place_for_card_substation.webp", size=(card_xsize, card_ysize))
                                action [
                                    Function(place_card_in_slot, row, i, chain),
                                    Hide("zoomed_chain")  
                                ]
                        else:
                            image "images/blackout/place_for_card_substation.webp":
                                size (card_xsize, card_ysize)
                                xalign 0.5  
                                yalign 0.5
                    elif card_path == "images/blackout/Cards/backcard_load.webp":
                        if ((not is_attack_phase and not chain.get_is_ai_chain()) and selected_player_card is not None and selected_player_card.get_primary_object().get_primary_object_type() == PrimaryObjectType.LOAD):
                            imagebutton:
                                xalign 0.5
                                yalign 0.5
                                sensitive zoomed
                                idle Transform("images/blackout/selected_place_for_card_load.webp", size=(card_xsize, card_ysize))
                                action [
                                    Function(place_card_in_slot, row, i, chain),
                                    Hide("zoomed_chain")  
                                ]
                        else:
                            image "images/blackout/place_for_card_load.webp":
                                size (card_xsize, card_ysize)
                                xalign 0.5  
                                yalign 0.5
                    elif card_path == "images/blackout/place_for_card_mpei_graduate.webp":
                        if ((not is_attack_phase and not chain.get_is_ai_chain()) and row.get_primary_object() is not None and 
                                selected_player_card is not None and
                                selected_player_card.get_ability() is not None and
                                selected_player_card.get_ability().get_special_action() is not None and
                                selected_player_card.get_ability().get_special_action().get_special_ability_type() == SpecialAbilityType.MPEI_GRADUATE):
                            imagebutton:
                                xalign 0.5
                                yalign 0.5
                                sensitive zoomed
                                idle Transform("images/blackout/selected_place_for_card_mpei_graduate.webp", size=(card_xsize, card_ysize))
                                action [
                                    Function(place_card_in_slot, row, i, chain),
                                    Hide("zoomed_chain")
                                ]
                        else:
                            image "images/blackout/place_for_card_mpei_graduate.webp":
                                size (card_xsize, card_ysize)
                                xalign 0.5  
                                yalign 0.5

                    elif card_path == "images/blackout/place_for_card_main_protection.webp":
                        if ((not is_attack_phase and not chain.get_is_ai_chain()) and (row.get_primary_object() is not None and 
                            (selected_player_card is not None and 
                            selected_player_card.get_ability().get_protection() is not None and 
                            (selected_player_card.get_ability().get_protection().get_protection_type() == ProtectionType.MAIN or
                            selected_player_card.get_ability().get_protection().get_protection_type() == ProtectionType.RZA_PROTECTION)))):
                            imagebutton:
                                xalign 0.5
                                yalign 0.5
                                sensitive zoomed
                                idle Transform("images/blackout/selected_place_for_card_main_protection.webp", size=(card_xsize, card_ysize))
                                action [
                                    Function(place_card_in_slot, row, i, chain),
                                    Hide("zoomed_chain")  
                                ]
                        else:
                            image "images/blackout/place_for_card_main_protection.webp":
                                size (card_xsize, card_ysize)
                                xalign 0.5  
                                yalign 0.5
                    elif card_path == "images/blackout/place_for_card_backup_protection.webp":
                        if ((not is_attack_phase and not chain.get_is_ai_chain()) and row.get_primary_object() is not None and 
                                (selected_player_card is not None and 
                                selected_player_card.get_ability().get_protection() is not None) and 
                                (selected_player_card.get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_MF or
                                selected_player_card.get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_GROUND or
                                selected_player_card.get_ability().get_protection().get_protection_type() == ProtectionType.RZA_PROTECTION)):
                            imagebutton:
                                xalign 0.5
                                yalign 0.5
                                sensitive zoomed
                                idle Transform("images/blackout/selected_place_for_card_backup_protection.webp", size=(card_xsize, card_ysize))
                                action [
                                    Function(place_card_in_slot, row, i, chain),
                                    Hide("zoomed_chain")  
                                ]
                        else:
                            image "images/blackout/place_for_card_backup_protection.webp":
                                size (card_xsize, card_ysize)
                                xalign 0.5  
                                yalign 0.5
                    elif card_path == "images/blackout/place_for_card_second_backup_protection.webp":
                        if ((not is_attack_phase and not chain.get_is_ai_chain()) and row.get_primary_object() is not None and 
                                (selected_player_card is not None and 
                                selected_player_card.get_ability().get_protection() is not None) and 
                                (selected_player_card.get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_MF or
                                selected_player_card.get_ability().get_protection().get_protection_type() == ProtectionType.BACKUP_GROUND or
                                selected_player_card.get_ability().get_protection().get_protection_type() == ProtectionType.RZA_PROTECTION)):
                            imagebutton:
                                xalign 0.5
                                yalign 0.5
                                sensitive zoomed
                                idle Transform("images/blackout/selected_place_for_card_second_backup_protection.webp", size=(card_xsize, card_ysize))
                                action [
                                    Function(place_card_in_slot, row, i, chain),
                                    Hide("zoomed_chain")  
                                ]
                        else:
                            image "images/blackout/place_for_card_second_backup_protection.webp":
                                size (card_xsize, card_ysize)
                                xalign 0.5  
                                yalign 0.5
                else:
                    if card_path == "images/blackout/Cards/backcard_station.webp":
                        if (i == 2 and is_attack_phase and chain.get_is_ai_chain() and selected_player_card is not None and
                            ((selected_player_card is not None and 
                            row.get_primary_object().get_primary_object().get_ground_protection_number() <= 0 and 
                            selected_player_card.get_short_circuit().get_short_circuit_type() == ShortCircuitType.GROUND) or
                            (selected_player_card is not None and 
                            row.get_primary_object().get_primary_object().get_mf_protection_number() <= 0 and 
                            selected_player_card.get_short_circuit().get_short_circuit_type() == ShortCircuitType.MF))):
                            image card_path:
                                size (card_xsize, card_ysize)
                                xalign 0.5  
                                yalign 0.5
                            imagebutton:
                                xalign 0.5
                                yalign 0.5
                                sensitive zoomed
                                idle Transform("images/blackout/selected_card_place.webp", size=(card_xsize, card_ysize))
                                action [
                                    Function(place_card_in_slot, row, i, chain),
                                    Hide("zoomed_chain")  
                                ]
                        else:
                            image card_path:
                                size (card_xsize, card_ysize)
                                xalign 0.5  
                                yalign 0.5
                        
                        if row.get_primary_object().get_primary_object().get_ground_protection_number() > 0:
                            image "images/blackout/ground_protected.webp":
                                size (shield_xsize, shield_ysize)
                                xalign 0.5  
                                yalign 0.4
                            if True:
                                text "[row.get_primary_object().get_primary_object().get_ground_protection_number()]" xalign 0.5 yalign 0.4 color "#000000" size shield_text_size
                        if row.get_primary_object().get_primary_object().get_mf_protection_number() > 0:
                            image "images/blackout/mf_protected.webp":
                                size (shield_xsize, shield_ysize)
                                xalign 0.5  
                                yalign 0.95
                            if True:
                                text "[row.get_primary_object().get_primary_object().get_mf_protection_number()]" xalign 0.5 yalign 0.85 color "#000000" size shield_text_size
                    elif card_path == "images/blackout/Cards/backcard_substation.webp":
                        if (i == 2 and is_attack_phase and chain.get_is_ai_chain() and row.get_primary_object() is not None and
                            ((selected_player_card is not None and 
                            row.get_primary_object().get_primary_object().get_ground_protection_number() <= 0 and 
                            selected_player_card.get_short_circuit().get_short_circuit_type() == ShortCircuitType.GROUND) or
                            (selected_player_card is not None and 
                            row.get_primary_object().get_primary_object().get_mf_protection_number() <= 0 and 
                            selected_player_card.get_short_circuit().get_short_circuit_type() == ShortCircuitType.MF))):
                            image card_path:
                                size (card_xsize, card_ysize)
                                xalign 0.5  
                                yalign 0.5
                            imagebutton:
                                xalign 0.5
                                yalign 0.5
                                sensitive zoomed
                                idle Transform("images/blackout/selected_card_place.webp", size=(card_xsize, card_ysize))
                                action [
                                    Function(place_card_in_slot, row, i, chain),
                                    Hide("zoomed_chain")  
                                ]
                        else:
                            image card_path:
                                size (card_xsize, card_ysize)
                                xalign 0.5  
                                yalign 0.5

                        if row.get_primary_object().get_primary_object().get_ground_protection_number() > 0:
                            image "images/blackout/ground_protected.webp":
                                size (shield_xsize, shield_ysize)
                                xalign 0.5  
                                yalign 0.4
                            if True:
                                text "[row.get_primary_object().get_primary_object().get_ground_protection_number()]" xalign 0.5 yalign 0.4 color "#000000" size shield_text_size
                        if row.get_primary_object().get_primary_object().get_mf_protection_number() > 0:
                            image "images/blackout/mf_protected.webp":
                                size (shield_xsize, shield_ysize)
                                xalign 0.5  
                                yalign 0.95
                            if True:
                                text "[row.get_primary_object().get_primary_object().get_mf_protection_number()]" xalign 0.5 yalign 0.85 color "#000000" size shield_text_size
                    elif card_path == "images/blackout/Cards/backcard_load.webp":
                        if (i == 2 and is_attack_phase and chain.get_is_ai_chain() and selected_player_card is not None and
                            ((selected_player_card is not None and 
                            row.get_primary_object().get_primary_object().get_ground_protection_number() <= 0 and 
                            selected_player_card.get_short_circuit().get_short_circuit_type() == ShortCircuitType.GROUND) or
                            (selected_player_card is not None and 
                            row.get_primary_object().get_primary_object().get_mf_protection_number() <= 0 and 
                            selected_player_card.get_short_circuit().get_short_circuit_type() == ShortCircuitType.MF))):
                            image card_path:
                                size (card_xsize, card_ysize)
                                xalign 0.5  
                                yalign 0.5
                            imagebutton:
                                xalign 0.5
                                yalign 0.5
                                sensitive zoomed
                                idle Transform("images/blackout/selected_card_place.webp", size=(card_xsize, card_ysize))
                                action [
                                    Function(place_card_in_slot, row, i, chain),
                                    Hide("zoomed_chain")  
                                ]
                        else:
                            image card_path:
                                size (card_xsize, card_ysize)
                                xalign 0.5  
                                yalign 0.5

                        if row.get_primary_object().get_primary_object().get_ground_protection_number() > 0:
                            image "images/blackout/ground_protected.webp":
                                size (shield_xsize, shield_ysize)
                                xalign 0.5  
                                yalign 0.4
                            if True:
                                text "[row.get_primary_object().get_primary_object().get_ground_protection_number()]" xalign 0.5 yalign 0.4 color "#000000" size shield_text_size
                        if row.get_primary_object().get_primary_object().get_mf_protection_number() > 0:
                            image "images/blackout/mf_protected.webp":
                                size (shield_xsize, shield_ysize)
                                xalign 0.5  
                                yalign 0.95
                            if True:
                                text "[row.get_primary_object().get_primary_object().get_mf_protection_number()]" xalign 0.5 yalign 0.85 color "#000000" size shield_text_size
                    else:
                        $ xalign_doubled_set = 3.0 if zoomed else 1.0
                        $ xalign_protection = -2.0 if zoomed else 0.0
                        if (i == 0 and is_attack_phase and chain.get_is_ai_chain() and row.get_mpei_graduate() is not None and selected_player_card is not None and
                            selected_player_card.get_ability().get_special_action() is not None and
                            selected_player_card.get_ability().get_special_action().get_special_ability_type() == SpecialAbilityType.DREAM_JOB):
                            image get_card_image(row_method):
                                size (card_xsize, card_ysize)
                                xalign 0.5  
                                yalign 0.5
                            imagebutton:
                                xalign 0.5
                                yalign 0.5
                                sensitive zoomed
                                idle Transform("images/blackout/selected_card_place.webp", size=(card_xsize, card_ysize))
                                action [
                                    Function(place_card_in_slot, row, i, chain),
                                    Hide("zoomed_chain")  
                                ]
                        elif (i == 1 and row.get_main_protection() is not None):
                            if row.get_main_protection().get_ability().get_protection().get_is_doubled():
                                image get_card_image(row.get_main_protection().get_ability().get_protection().get_card_double_set()):
                                    size (card_xsize, card_ysize)
                                    xalign xalign_doubled_set 
                                    yalign 0.5
                                image get_card_image(row_method):
                                    size (card_xsize, card_ysize)
                                    xalign xalign_protection  
                                    yalign 0.5
                                if (is_attack_phase and chain.get_is_ai_chain() and row.get_mpei_graduate() is None and selected_player_card is not None and
                                    selected_player_card.get_ability().get_special_action() is not None and 
                                    chain.can_attack_protection(row.get_main_protection()) and
                                    (selected_player_card.get_ability().get_special_action().get_special_ability_type() == SpecialAbilityType.CYBER_ATTACK or
                                    selected_player_card.get_ability().get_special_action().get_special_ability_type() == SpecialAbilityType.SETTING_ERROR) and
                                    selected_player_card.get_ability().get_special_action().get_special_ability_type() != SpecialAbilityType.DOUBLE_SET):
                                    imagebutton:
                                        xalign 0.5
                                        yalign 0.5
                                        sensitive zoomed
                                        idle Transform("images/blackout/selected_card_place.webp", size=(card_xsize_wide, card_ysize_wide))
                                        action [
                                            Function(place_card_in_slot, row, i, chain),
                                            Hide("zoomed_chain")  
                                        ]
                            else:
                                image get_card_image(row_method):
                                    size (card_xsize, card_ysize)
                                    xalign 0.5  
                                    yalign 0.5
                                if (is_attack_phase and chain.get_is_ai_chain() and row.get_mpei_graduate() is None and selected_player_card is not None and
                                    selected_player_card.get_ability().get_special_action() is not None and 
                                    ((chain.can_attack_protection(row.get_main_protection()) and selected_player_card.get_ability().get_special_action().get_special_ability_type() == SpecialAbilityType.CYBER_ATTACK) or
                                    (chain.can_attack_protection(row.get_main_protection()) and selected_player_card.get_ability().get_special_action().get_special_ability_type() == SpecialAbilityType.SETTING_ERROR)) and
                                    selected_player_card.get_ability().get_special_action().get_special_ability_type() != SpecialAbilityType.DOUBLE_SET):
                                    imagebutton:
                                        xalign 0.5
                                        yalign 0.5
                                        sensitive zoomed
                                        idle Transform("images/blackout/selected_card_place.webp", size=(card_xsize, card_ysize))
                                        action [
                                            Function(place_card_in_slot, row, i, chain),
                                            Hide("zoomed_chain")  
                                        ]       
                        elif i == 3 and row.get_backup_protection() is not None:
                            if row.get_backup_protection().get_ability().get_protection().get_is_doubled():
                                image get_card_image(row.get_backup_protection().get_ability().get_protection().get_card_double_set()):
                                    size (card_xsize, card_ysize)
                                    xalign xalign_doubled_set 
                                    yalign 0.5
                                image get_card_image(row_method):
                                    size (card_xsize, card_ysize)
                                    xalign xalign_protection  
                                    yalign 0.5
                                if (is_attack_phase and chain.get_is_ai_chain() and row.get_mpei_graduate() is None and selected_player_card is not None and
                                    selected_player_card.get_ability().get_special_action() is not None and 
                                    ((chain.can_attack_protection(row.get_backup_protection()) and selected_player_card.get_ability().get_special_action().get_special_ability_type() == SpecialAbilityType.CYBER_ATTACK) or
                                    (chain.can_attack_protection(row.get_backup_protection()) and selected_player_card.get_ability().get_special_action().get_special_ability_type() == SpecialAbilityType.SETTING_ERROR)) and
                                    selected_player_card.get_ability().get_special_action().get_special_ability_type() != SpecialAbilityType.DOUBLE_SET):
                                    imagebutton:
                                        xalign 0.5
                                        yalign 0.5
                                        sensitive zoomed
                                        idle Transform("images/blackout/selected_card_place.webp", size=(card_xsize_wide, card_ysize_wide))
                                        action [
                                            Function(place_card_in_slot, row, i, chain),
                                            Hide("zoomed_chain")  
                                        ]
                            else:
                                image get_card_image(row_method):
                                    size (card_xsize, card_ysize)
                                    xalign 0.5  
                                    yalign 0.5
                                if (is_attack_phase and chain.get_is_ai_chain() and row.get_mpei_graduate() is None and selected_player_card is not None and
                                    selected_player_card.get_ability().get_special_action() is not None and 
                                    ((chain.can_attack_protection(row.get_backup_protection()) and selected_player_card.get_ability().get_special_action().get_special_ability_type() == SpecialAbilityType.CYBER_ATTACK) or
                                    (chain.can_attack_protection(row.get_backup_protection()) and selected_player_card.get_ability().get_special_action().get_special_ability_type() == SpecialAbilityType.SETTING_ERROR)) and
                                    selected_player_card.get_ability().get_special_action().get_special_ability_type() != SpecialAbilityType.DOUBLE_SET):
                                    imagebutton:
                                        xalign 0.5
                                        yalign 0.5
                                        sensitive zoomed
                                        idle Transform("images/blackout/selected_card_place.webp", size=(card_xsize, card_ysize))
                                        action [
                                            Function(place_card_in_slot, row, i, chain),
                                            Hide("zoomed_chain")  
                                        ]
                        elif i == 4 and row.get_second_backup_protection() is not None:
                            if row.get_second_backup_protection().get_ability().get_protection().get_is_doubled():
                                image get_card_image(row.get_second_backup_protection().get_ability().get_protection().get_card_double_set()):
                                    size (card_xsize, card_ysize)
                                    xalign xalign_doubled_set 
                                    yalign 0.5
                                image get_card_image(row_method):
                                    size (card_xsize, card_ysize)
                                    xalign xalign_protection 
                                    yalign 0.5
                                if (is_attack_phase and chain.get_is_ai_chain() and row.get_mpei_graduate() is None and selected_player_card is not None and
                                    selected_player_card.get_ability().get_special_action() is not None and 
                                    ((chain.can_attack_protection(row.get_second_backup_protection()) and selected_player_card.get_ability().get_special_action().get_special_ability_type() == SpecialAbilityType.CYBER_ATTACK) or
                                    (chain.can_attack_protection(row.get_second_backup_protection()) and selected_player_card.get_ability().get_special_action().get_special_ability_type() == SpecialAbilityType.SETTING_ERROR)) and
                                    selected_player_card.get_ability().get_special_action().get_special_ability_type() != SpecialAbilityType.DOUBLE_SET):
                                    imagebutton:
                                        xalign 0.5
                                        yalign 0.5
                                        sensitive zoomed
                                        idle Transform("images/blackout/selected_card_place.webp", size=(card_xsize_wide, card_ysize_wide))
                                        action [
                                            Function(place_card_in_slot, row, i, chain),
                                            Hide("zoomed_chain")  
                                        ]
                            else:
                                image get_card_image(row_method):
                                    size (card_xsize, card_ysize)
                                    xalign 0.5  
                                    yalign 0.5
                                if (is_attack_phase and chain.get_is_ai_chain() and row.get_mpei_graduate() is None and selected_player_card is not None and
                                    selected_player_card.get_ability().get_special_action() is not None and 
                                    ((chain.can_attack_protection(row.get_second_backup_protection()) and selected_player_card.get_ability().get_special_action().get_special_ability_type() == SpecialAbilityType.CYBER_ATTACK) or
                                    (chain.can_attack_protection(row.get_second_backup_protection()) and selected_player_card.get_ability().get_special_action().get_special_ability_type() == SpecialAbilityType.SETTING_ERROR)) and
                                    selected_player_card.get_ability().get_special_action().get_special_ability_type() != SpecialAbilityType.DOUBLE_SET):
                                    imagebutton:
                                        xalign 0.5
                                        yalign 0.5
                                        sensitive zoomed
                                        idle Transform("images/blackout/selected_card_place.webp", size=(card_xsize, card_ysize))
                                        action [
                                            Function(place_card_in_slot, row, i, chain),
                                            Hide("zoomed_chain")  
                                        ]
                        else: 
                            image get_card_image(row_method):
                                size (card_xsize, card_ysize)
                                xalign 0.5  
                                yalign 0.5
                        
                        $ is_protection_placed = (
                                (i == 1 and row.get_main_protection() is not None and row.get_main_protection().get_ability().get_protection().get_is_doubled() == False) or 
                                (i == 3 and row.get_backup_protection() is not None and row.get_backup_protection().get_ability().get_protection().get_is_doubled() == False) or
                                (i == 4 and row.get_second_backup_protection() is not None and row.get_second_backup_protection().get_ability().get_protection().get_is_doubled() == False))
                        $ place_double_protection_card_condition = (i != 0 and 
                                not is_attack_phase and
                                selected_player_card is not None and
                                selected_player_card.get_ability().get_special_action() is not None and 
                                selected_player_card.get_ability().get_special_action().get_special_ability_type() == SpecialAbilityType.DOUBLE_SET and
                                is_protection_placed)
                        if (not chain.get_is_ai_chain() and place_double_protection_card_condition):
                            imagebutton:
                                xalign 0.5
                                yalign 0.5
                                sensitive zoomed
                                idle Transform("images/blackout/selected_card_place.webp", size=(card_xsize, card_ysize))
                                action [
                                    Function(place_card_in_slot, row, i, chain),
                                    Hide("zoomed_chain")  
                                ]

screen ai_card_move_animation(card, target_x, target_y):
    zorder 300
    
    timer 0.6 action Hide("ai_card_move_animation")

    frame:
        background None
        xpadding 0
        ypadding 0  
        at transform:
            # Начальная позиция - случайная карта из руки ИИ
            xpos 450 + (len(ai_hand) * 60)  # Примерная позиция в руке ИИ
            ypos -0.23
            linear 0.6 xpos target_x ypos target_y

        vbox:
            $ card_image = get_card_image(card)
            image card_image:
                size (50, 80)  # Меньший размер для карты на поле

screen ai_attack_card_move_animation(card, target_x, target_y):
    zorder 300
    default animation_complete = False
    
    timer 1.0 action Hide("ai_attack_card_move_animation")

    frame:
        background None
        xpadding 0
        ypadding 0  
        at transform:
            # Начальная позиция - случайная карта из руки ИИ
            xpos 450 + (len(ai_hand) * 60)  # Примерная позиция в руке ИИ
            ypos -0.23
            linear 0.6 xpos target_x ypos target_y

        vbox:
            $ card_image = get_card_image(card)
            image card_image:
                size (50, 80)  # Меньший размер для карты на поле

# Трансформация только для анимации наведения
transform card_hover_animation:
    # Начальное состояние (совпадает с нормальной картой)
    size (200, 300)
    yoffset 0
    
    # Анимация наведения
    easein 0.2 size (320, 480) yoffset -340
    
    # Остаемся в этом состоянии пока наведено
    block:
        size (320, 480)
        yoffset -340
    
    # Возврат при убирании курсора
    easeout 0.3 size (200, 300) yoffset 0

# Анимация появления описания
transform description_appear:
    alpha 0.0
    easein 0.3 alpha 1.0

# Трансформация для возврата карты в исходное положение
transform card_return:
    # Начинаем с текущего размера и позиции
    size (320, 480)
    yoffset -340
    easein 0.2 size (200, 300) yoffset 0

# Определяем трансформации отдельно
transform card_hovered:
    size (320, 480)
    yoffset -340
    easein 0.2 size (320, 480) yoffset -340

transform card_normal:
    size (200, 300)
    yoffset 0
    easeout 0.3 size (200, 300) yoffset 0

transform smooth_appear:
    alpha 0.0  # Начальная прозрачность
    yoffset -20  # Начальное смещение вверх
    pause 0.5
    parallel:
        ease 0.3 alpha 1.0  # Плавное появление
    parallel:
        ease 0.3 yoffset 0  # Плавное движение в исходную позицию