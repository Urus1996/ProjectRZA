label substation_kpp:
    scene black with dissolve

    "Через полтора часа Вы оказываетесь на подстанции «Юго-западная»."

    scene bg substation_south_west_kpp at fullscreen_option_2 with quick_dissolve
    play music track_1

    main_character "Здравствуйте!"
    "Через турникеты к Вам подходит статный мужчина. В его движениях и осанке читается привычка к дисциплине."
    show fake_security_guard norm at resize_character_option_2 with quick_dissolve 
    main_character_thoughts "Серьезный парень. Держу пари, он не разменивается на пустое."
    main_character "Здравствуйте! Вам должны были позвонить по поводу моего приезда."
    
    fake_security_guard "Здравствуйте. Можно документ, удостоверяющий личность?"
    
    play sound take_1
    main_character "Держите."
    
    fake_security_guard "..."
    "Охранник внимательно изучает Ваш документ."
    "После чего достает свой телефон, начинает что-то там искать и набирать текст."
    
    fake_security_guard "Все в порядке."
    play sound take_1
    "Он возвращает Ваш документ."
    fake_security_guard "Сейчас за Вами спустятся. Подождите пару минут."
    
    scene black with dissolve
    "Спустя какое-то время ожидания на КПП, к Вам действительно приходит сотрудник подстанции."
    
    scene bg substation_south_west_kpp at fullscreen_option_2 with quick_dissolve
    show alina norm at resize_character with quick_dissolve 

    alina_from_substation "Приветствую!"
    alina_from_substation "Меня зовут Алина, я буду Вас сопровождать."
    alina_from_substation "У нас в последнее время то и дело твориться что-то неладное."
    alina_from_substation "Пройдемте."
    
    scene black with quick_dissolve

    play sound steps_on_floor
    alina_from_substation "Я покажу Вам отчет по последней аварии."
    alina_from_substation "Мы уже пытались изучить причины, но Вы все равно посмотрите."

    scene bg alinas_room at fullscreen_option_3 with quick_dissolve
    
    alina_from_substation "Вот мой кабинет."
    show alina norm at resize_character with quick_dissolve 
    alina_from_substation "На столе все материалы."
    
    alina_from_substation "Нас интересует вторая защита. Мы её смотрели, выдержка времени была задана неправильно - 0,5 секунд."
    alina_from_substation "Хотя по протоколу изначально её выставляли верной."
    alina_from_substation "А с уставкой по току всё нормально: отстройка производилась по условию самозапуска двигателей, 600 ампер."
    alina_from_substation "Если что, первичные схемы у нас разнесённые."
    alina_from_substation "Вот, можете проверить."
    
    main_character_thoughts "Серьезно? {w}Мне надо пересчитать уставки? Они сами не в силах?" 
    main_character_thoughts "Хотя, если косяк с нашей стороны, то лучше стараться вести себя максимально профессионально." 
    main_character "Ну что же, посчитаем..."

    hide alina norm with quick_dissolve

    jump alina_task_1_menu

    
label alina_task_1_menu:
    $ special_case = False

    screen task_1_question():
        frame:
            background "#000000"  # Цвет заливки
            xpadding 20
            ypadding 10
            xalign 0.5
            yalign 0.2
            has vbox
            text "Рассчитать выдержку времени и ток срабатывания второй защиты." text_align 0.5 xpos 0 ypos 0 size 30 color "#3ad48f"
    
    show screen task_1_question
    show alina_task_1:
        xpos 340
        ypos 290
        zoom 1.0

    menu:
        "Получается, что время срабатывания второй защиты 2 секунды, а ток срабатывания 180 ампер.":
            $ false_answer_count_for_character_reaction = false_answer_count_for_character_reaction + 1
            hide alina_task_1
            hide screen task_1_question
            
            if false_answer_count_for_character_reaction >= 3:
                main_character_thoughts "И как мне теперь смотреть Федосееву в глаза?" 
            else:
                main_character_thoughts "Всё-таки гложат меня сомнения в этом..." 

            jump alina_task_1_menu

        "Получается, что время срабатывания второй защиты 0,7 секунд, а ток срабатывания 300 ампер.":
            $ false_answer_count_for_character_reaction = false_answer_count_for_character_reaction + 1
            hide alina_task_1
            hide screen task_1_question

            if false_answer_count_for_character_reaction >= 3:
                main_character_thoughts "И как мне теперь смотреть Федосееву в глаза?" 
            else:
                main_character_thoughts "А 0,7 секунд получилось, потому что мы к 0,2 секундам прибавили 0,5..." 
                main_character_thoughts "Нет, что-то не то." 

            jump alina_task_1_menu

        "Получается, что время срабатывания второй защиты 1 секунда, а ток срабатывания 540 ампер.":
            $ false_answer_count_for_character_reaction = 0
            $ special_case = False
            hide alina_task_1
            hide screen task_1_question

            jump alina_task_1_true

label alina_task_1_true:
    show alina norm at resize_character with quick_dissolve 
    main_character "Здесь не только выдержка времени, но и ток срабатывания заданы неправильно."
    
    alina_from_substation "И ток срабатывания? Как так?" 
    alina_from_substation "Всё раньше работало исправно... Да мы и не меняли ничего."
    
    main_character "У вас проблемы только с этой защитой?"
    
    alina_from_substation "Нет. Неделю назад не сработала дифференциальная защита линий."
    alina_from_substation "Но у этой защиты все текущие уставки совпадают с теми, что указаны в протоколе, когда их изначально выставляли."

    play sound take_1
    alina_from_substation "Вот."
    alina_from_substation "КЗ возникло в этом месте, и защита не сработала."

    hide alina norm with quick_dissolve
    
    jump alina_task_2_menu
    
label alina_task_2_menu:
    $ special_case = False

    screen alina_task_2_question():
        frame:
            background "#000000"  # Цвет заливки
            xpadding 20
            ypadding 10
            xalign 0.5
            yalign 0.2
            has vbox
            text "По какой причине поперечные дифференциальные токовые направленные\nзащиты РЗ1 и РЗ2 могут не отключить КЗ в месте установки РЗ1?" text_align 0.5 xpos 0 ypos 0 size 30 color "#2adefd"

    show screen alina_task_2_question
    show alina_task_2:
        xpos 560
        ypos 320
        zoom 1.0

    menu:
        "Из-за наличия зон каскадного действия РЗ1 и РЗ2.":
            $ false_answer_count_for_character_reaction = false_answer_count_for_character_reaction + 1
            hide alina_task_2
            hide screen alina_task_2_question

            if false_answer_count_for_character_reaction >= 3:
                show alina norm at resize_character with quick_dissolve 
                alina_from_substation "Вы так долго думаете. А Вы точно из НТИ?" 
                hide alina norm with quick_dissolve
            else:
                main_character_thoughts "Хотя..." 
                main_character_thoughts "Каскадное действие РЗ2 тут ни при чём."

            jump alina_task_2_menu

        "Из-за наличия \"мёртвой зоны\" у ОНМ защит РЗ1 и РЗ2.":
            $ false_answer_count_for_character_reaction = false_answer_count_for_character_reaction + 1
            hide alina_task_2
            hide screen alina_task_2_question

            if false_answer_count_for_character_reaction >= 3:
                show alina norm at resize_character with quick_dissolve 
                alina_from_substation "Вы так долго думаете. А Вы точно из НТИ?" 
                hide alina norm with quick_dissolve
            else:
                main_character_thoughts "Хотя..." 
                main_character_thoughts "\"Мёртвая зона\" у РЗ2 тут ни при чём."

            jump alina_task_2_menu

        "Из-за наличия зоны каскадного действия РЗ2 и \"мёртвой зоны\" ОНМ у защиты РЗ1.":
            $ false_answer_count_for_character_reaction = 0
            $ special_case = False
            hide alina_task_2
            hide screen alina_task_2_question

            jump alina_task_2_true

label alina_task_2_true:    
    show alina norm at resize_character with quick_dissolve 
    main_character "Думаю, что так произошло из-за наличия зоны каскадного действия РЗ2 и \"мертвой зоны\" ОНМ у РЗ1. Тут дело не в уставках."
    
    alina_from_substation "Хмм.. {w}Да, звучит здраво!"
    
    main_character_thoughts "А то, что мы им внедрили, как раз не затрагивало поперечные защиты линий. Значит, в неисправностях виновата не наша сторона."
    main_character_thoughts "Пронесло, однако."
    
    main_character "Можно взглянуть на релейные стенды?"
    alina_from_substation "Можно, конечно, но зачем?"
    alina_from_substation "Там нет каких-либо повреждений. Мы бы это отразили в письменном обращении в вашу корпорацию."

    main_character "Мы ведь только что выявили, что оказывается ток срабатывания у реле было выставлено неверно."
    main_character "Быть может, и в релейном зале что-то упущено."
    
    alina_from_substation "Ну хорошо, идем."
    hide alina norm with quick_dissolve

    scene bg relay_room with fade

    show alina norm at resize_character with quick_dissolve 
    
    alina_from_substation "Это здесь."
    
    main_character "Кто имеет доступ к этим стендам?"
    
    alina_from_substation "Только я и еще один релейщик, который как раз выставлял уставки." 
    alina_from_substation "Он сейчас в отпуске, но, когда он все выставил, я проконтролировала результат." 
    alina_from_substation "Кстати, давайте заодно взглянем на защиты трансформатора, к которым вы когда-то подключали свои устройства. С ними-то всё должно быть нормально."
    
    play sound item_falling_to_floor
    
    hide alina norm with quick_dissolve
    show alina shocked at resize_character with quick_dissolve 
    stop music
    alina_from_substation "Ой, что это было?!"
    
    transform move_right:
        xalign 0.5
        yalign 1.0  
        zoom 0.8
        linear 0.7 xalign 0.8 
        
    show fake_security_guard norm at left:
        zoom 1.15
        xalign -0.5
        yalign 0.0
        linear 1.0 xalign 0
    hide alina shocked with quick_dissolve
    show alina norm at move_right 
    main_character "А, это Вы."
    play music track_1
    
    fake_security_guard "Извините, у меня телефон выпал."

    transform alina_stay_right:
        xalign 0.8
        yalign 1.0
        zoom 0.8
    hide alina norm with quick_dissolve
    show alina smile at alina_stay_right with quick_dissolve 
    
    alina_from_substation "Макар, разве Вы не должны быть на посту?"
    
    fake_security_guard "Так ведь это... {w}обед. {w}Меня напарник заменяет." 
    fake_security_guard "Я это... {w}стол накрыл." 
    fake_security_guard "Вот вас искал. Вы ж, наверное, голодные, а впереди ещё полдня. Может, присоединитесь?"
    
    main_character_thoughts "С учетом того, что утром завтрак миновал меня из-за внештатной ситуации, то я вряд ли откажусь."
    
    main_character "Если честно, я не против. Наше дело пока может подождать на полчаса, верно?"
    
    alina_from_substation "Да, конечно. Макар, ну ты как всегда появляешься внезапно и в нужное время."
    
    fake_security_guard "Давайте. Жду вас."
    hide fake_security_guard norm with quick_dissolve
    transform slide_center:
        xalign 0.8
        yalign 1.0  
        zoom 0.8
        linear 0.7 xalign 0.5 
    show alina smile at slide_center
    
    main_character_thoughts "Секунду. Охраннику вообще положено сюда заходить?"
    
    main_character "Алина, а Вам не показалось странным, что охраннику не следует посещать такие помещения без должного допуска?"
    
    hide alina smile with quick_dissolve
    show alina norm at resize_character with quick_dissolve 
    alina_from_substation "Так у нас подстанция не большая, все свои." 
    hide alina norm with quick_dissolve
    show alina smile at resize_character with quick_dissolve 
    alina_from_substation "К тому же, Макар мой хороший знакомый. Он постоянно со всеми приветливый и интересуется как дела на подстанции."
    
    main_character "Понимаю. Но всё-таки старайтесь хотя бы перед проверкой из министерства такого не допускать. Формально все правила должны соблюдаться."
    
    hide alina smile with quick_dissolve
    show alina norm at resize_character with quick_dissolve 
    main_character "Так, давайте только на защиты трансформатора быстренько глянем."
    
    alina_from_substation "Хорошо, они там."
    
    hide alina norm with quick_dissolve

    "Вы находите нужные реле." 
    "И замечаете, что у реле оторваны контакты."
    "На стенке стенда Вы замечаете приклееный лист бумаги с изображением схемы соединения."
    
    jump alina_task_3_menu
    
label alina_task_3_menu:
    $ special_case = False

    screen alina_task_3_question():
        frame:
            background "#000000"  # Цвет заливки
            xpadding 20
            ypadding 10
            xalign 0.5
            yalign 0.1
            has vbox
            text "Фрагмент схемы какой защиты трансформатора приведен на схеме?" text_align 0.5 xpos 0 ypos 0 size 30 color "#2adefd"

    show screen alina_task_3_question
    show alina_task_3:
        xpos 650
        ypos 200
        zoom 1.0

    menu:
        "Дифференциальной отсечки":
            $ false_answer_count_for_character_reaction = 0
            $ special_case = False
            hide alina_task_3
            hide screen alina_task_3_question

            jump alina_task_3_true

        "Дифференциальной защиты без торможения":
            $ false_answer_count_for_character_reaction = false_answer_count_for_character_reaction + 1

            if false_answer_count_for_character_reaction >= 3:
                alina_from_substation "Ну что Вы там засмотрелись? Там что-то интересное?" 
            else:
                main_character_thoughts "Мне кажется..." 
                main_character_thoughts "Можно более точно определить, что это за защита."

            jump alina_task_3_menu

        "Дифференциальной защиты с торможением.":
            $ false_answer_count_for_character_reaction = false_answer_count_for_character_reaction + 1

            if false_answer_count_for_character_reaction >= 3:
                alina_from_substation "Ну что Вы там засмотрелись? Там что-то интересное?" 
            else:
                main_character_thoughts "Кажется у меня глаз замылился уже." 
                main_character_thoughts "Тут же нет тормозной обмотки."

            jump alina_task_3_menu
    
label alina_task_3_true:
    main_character "Смотрите, здесь контакты дифференциальной отсечки оторваны. Причем видно, что их оторвали специально, это не некачественный монтаж."
    
    show alina norm at resize_character with quick_dissolve 
    alina_from_substation "..."
    
    alina_from_substation "Даже не знаю, что сказать."
    
    main_character "Какая-то мистика у вас тут происходит, согласитесь?"
    
    alina_from_substation "Мы на камерах никого не видели, чтобы здесь кто-то что-то таким промышлял. Я лично смотрела записи."
    
    main_character "Ладно, давайте после обеда пойдем в зал, где вы храните записи с камер."
    
    alina_from_substation "Хорошо. Тогда Вы идите, а мне нужно из своего кабинета кое-что забрать."

    scene black with dissolve
    scene bg substation_corridor with dissolve
    
    main_character_thoughts "Ситуация, как говорил Антон Алексеевич, действительно схожа с нашей."
    main_character_thoughts "Как-будто заговор против нас какой-то. Надеюсь, в штабе уже всё решили и нашли этого саботажника..."
    
    main_character_thoughts "Так." 
    main_character_thoughts "А ведь мне не сказали куда идти." 
    stop music
    main_character_thoughts "..." 
    pause 1.0
    play music track_1
    main_character_thoughts "А, наверное, в комнату охраны, раз он приглашал. Где-то в начале коридора."

    scene black with dissolve
    
    play sound door_knock

    main_character "Можно?"

    scene bg guard_room at fullscreen_option_4 with quick_dissolve
    play sound door_closing
    
    main_character_thoughts "Никого. Видимо, не сюда." 
    main_character_thoughts "Секунду..." 
    play sound shine
    
    image bg_guard_room_zoomed:
        "act I/backgrounds/bg guard_room.webp"
        zoom 2.0
        xanchor 0.0
        yanchor 0.1
        xpos 0.0
        ypos 0.0
    scene bg_guard_room_zoomed

    main_character_thoughts "Зачем охраннику куртка из экранирующей ткани? {w}Зачем ему защищаться от воздействия электрического поля? {w}Он же не должен проводить работы в ЗРУ."

    image bg_guard_room_unzoomed:
        "act I/backgrounds/bg guard_room.webp"
        zoom 2.0
        xanchor 0.0
        yanchor 0.1
        xpos 0.0
        ypos 0.0
        linear 3.0 zoom 1.2 yanchor 0.0
    scene bg_guard_room_unzoomed

    main_character_thoughts "Всё-таки подозрительно он себя ведет, мне кажется." 
    main_character_thoughts "Раз он ждет нас в другом помещении, то стоит тут слегка осмотреться. Как сказала Алина, мы все здесь свои, так что мне нечего стесняться."
    
    jump guard_room_look_around_menu

label guard_room_look_around_menu:
    $ special_case = True
    menu:
        "осмотреть куртку":
            main_character_thoughts "В кармане только небольшой ключ. Не понятно от чего."
            jump guard_room_look_around_menu
        "осмотреть столы":
            main_character_thoughts "На столе в углу только листы распоряжений с зарядкой от телефона, на другом - ручка со сканвордом и конфетка."
            jump guard_room_look_around_menu
        "осмотреть плакаты":
            main_character_thoughts "Ого, он тоже слушает Ранву."
            main_character_thoughts "Скоро концерт. Надеюсь, я смогу прийти."
            jump guard_room_look_around_menu
        "осмотреть мусорную корзину":
            jump look_trash
    
label look_trash:
    "Среди скомканных записок Вы находите это."

    play sound take_1
    show fake_guard_blank_1:
        xpos 700
        ypos 100
        zoom 0.5
        
    main_character_thoughts "А вот и детальное описание действий для корректировки уставки." 
    main_character_thoughts "Четырнадцатое мая... Получается, он изменил уставки после того как мы подключили к ним наше устройство." 
    main_character_thoughts "А через несколько дней нам как раз сообщили о неисправности."
    
    main_character_thoughts "Судя по таким простым действиям, которые легко запомнить, он не шибко-то разбирается в релейке." 
    main_character_thoughts "Это объясняет, почему он, по словам Алины, такой приветливый: просто хотел втереться в доверие, чтобы узнать как настроить реле, чтобы оно не сработало в нужный момент."
    
    main_character_thoughts "Нужно сказать об этом Алине."

    play sound door_closing
    hide fake_guard_blank_1 with quick_dissolve
    show fake_security_guard norm at resize_character_option_2 with quick_dissolve 
    
    fake_security_guard "А, вот Вы где. Я вас уже заждался с Алиной.."

    stop music fadeout 0.5
    
    fake_security_guard "И что Вы тут делаете?"
    "В это мгновение вы оба оцепенели."
    fake_security_guard "Вы ведь знаете, что не вежливо заходить в чужую комнату без приглашения?"
    
    main_character "Что Вы делали в релейном зале?"
    
    fake_security_guard "Я же говорил, что вас искал."
    
    main_character "А что Вы делали там четырнадцатого мая?"
    main_character "И сегодня мы с Алиной даже не услышали как Вы вошли. Может, из-за того, что Вы уже там были?"
    
    fake_security_guard "Я помню что ли? И вообще, к чему такие вопросы?"
    
    main_character "Вам стоит чаще выкидывать мусор."
    "Вы показываете ему листок с текстом."
    
    fake_security_guard "Я это впервые вижу. Вообще не моё."
    
    main_character_thoughts "Если он был в релейном зале, то он скорее всего пришел туда с другой бумажкой, в которой так же описаны действия."
    
    main_character "Можете показать свои карманы?"
    
    fake_security_guard "Ну, что будет, если не покажу?"
    
    main_character "Тогда я сообщу вашему руководству, что вы замешаны в деятельности по причинению ущерба энергетике страны." 
    main_character "И ответите по всей строгости закона. А то, что этот лист принадлежит Вам, определят по почерку."
    
    hide fake_security_guard norm with quick_dissolve
    show fake_security_guard shame at resize_character with quick_dissolve 
    fake_security_guard "..."
    
    fake_security_guard "Тогда у меня не остается выбора." 
    hide fake_security_guard shame with quick_dissolve
    show fake_security_guard attack at resize_character with quick_dissolve 
    fake_security_guard "Я скажу Алине, что Вы ушли отсюда по своим делам."

    jump fake_guard_is_attacking

label fake_guard_is_attacking:
    play sound heartbeat
    call screen timed_menu([
        {"caption": "Лечь под кроватью", "value": "hide"},
        {"caption": "Позвать на помощь", "value": "help"},
        {"caption": "Атаковать", "value": "attack"}
    ], duration=2.5)
    
    if _return == "hide":
        jump alina_guard_me_confrontation
    elif _return == "help":
        jump alina_guard_me_confrontation
    elif _return == "attack":
        jump alina_guard_me_confrontation
    elif _return == "auto_choice":
        jump alina_guard_me_confrontation
    
label alina_guard_me_confrontation:    
    stop sound
    alina_from_substation "Макар!"

    play sound door_closing
    hide fake_security_guard attack
    transform move_left:
        xalign 0.5
        yalign -0.1  
        zoom 0.75
        linear 0.7 xalign 0.0
    transform move_right:
        zoom 0.8
        xalign 0.5
        yalign 1.0 
        linear 0.7 xalign 0.8  
    show alina shocked_without_planshet at move_right with quick_dissolve 
    show fake_security_guard attack_look at move_left
    
    alina_from_substation "Макар, что ты делаешь?!"
    
    fake_security_guard "Алина?.. {w}Это... {w}Тут рылись в моих вещах и хотели подбросить мне бумажки, чтобы все считали, будто это я виноват в авариях!"
    
    alina_from_substation "Макар, я только что посмотрела записи с камер." 
    alina_from_substation "Это ты сегодня отрывал контакты у реле." 
    alina_from_substation "Этот грохот был не из-за твоего телефона, ты, испугавшись, что мы сейчас подойдем к стенду и тебя увидим, уронил реле и начал на ходу что-то придумывать, чтобы отвести от себя внимание."
    
    hide fake_security_guard attack_look
    transform stay_left:
        xalign 0.0
        yalign 1.0  
        zoom 0.8
    show fake_security_guard shame at stay_left with quick_dissolve 
    fake_security_guard "..."
    
    main_character "Покажите, что у Вас в карманах."
    
    "Охранник, после минутной вспышки жизни, что мелькнула прежде чем вошла Алина, достаёт из кармана помятый листок и медленно протягивает его Вам — без единого проблеска прежней энергии."
    
    play sound take_1
    show fake_guard_blank_2:
        xpos 700
        ypos 100
        zoom 0.5
    
    main_character "Видимо, Вы не успели всё закончить: мое прибытие в релейный отдел не входило в этот план."
    play sound take_1
    hide fake_guard_blank_2
    
    alina_from_substation "Макар, зачем всё это?!"
    
    fake_security_guard "Я... {w}Прости."

    play music sad_theme
    
    fake_security_guard "Мне нужны были деньги. Со мной связался один тип. Он мне обещал большую сумму за то, что я сделаю." 
    fake_security_guard "Этого бы хватило, на операцию. Он как будто бы знал, какая сумма мне нужна."
    
    hide alina shocked_without_planshet
    transform stay_right:
        zoom 0.75
        xalign 0.8
        yalign 1.0 
    show alina crying at stay_right with quick_dissolve 
    alina_from_substation "..."
    
    main_character "Кто с Вами связывался?"
    
    fake_security_guard "Не знаю. Он мне позвонил по телефону." 
    fake_security_guard "Сказал, что за все неисправности, что я внесу до сегодняшнего дня, хорошо заплатит. Главное, чтобы я успел и ваше устройство подкрутить." 
    fake_security_guard "Сначала он оставил мне небольшую часть денег в конверте в условном месте, а остальное, говорил, передаст после моей работы."
    
    main_character "Куртка из экранирующей ткани. Почему в этот раз её не надели?"
    
    fake_security_guard "Забыл. {w}Торопился. {w}А шкаф с защитами трансформатора можно было без ключа открыть." 
    fake_security_guard "Это куртка Димы, нашего релейщика. Он сейчас в отпуске, вот я и взял её, пока она бесхозная."
    
    main_character "Почему на предыдущих записях с камер ничего не было замечено, когда Алина их смотрела? Я про записи, когда Вы в первый раз релейку подкрутили."
    
    fake_security_guard "Так я их тогда обработал перед тем, как их показать. А сегодня, когда Вас увидел, то засуетился и не успел."
    
    main_character "Вы знаете, что мне придётся это сделать."
    
    fake_security_guard "..."

    scene black with dissolve
    
    jump police_arrest_makar

label police_arrest_makar:
    image police_take_fake_security_guard_zoomed:
        "act I/backgrounds/bg police_take_fake_security_guard.webp"
        zoom 3.0
        xanchor 0.25
        yanchor 0.6
        xpos 0.0
        ypos 0.0
        linear 20.0 yanchor 0.1
    scene police_take_fake_security_guard_zoomed with dissolve

    main_character_thoughts "Человек, загнанный в угол обстоятельствами, готовый на всё ради спасения себя или близкого. Жаль, конечно... Но в энергетике нет места таким исключениям." 
    main_character_thoughts "Одна ошибка — и целый город может остаться без света. Одна неправильная уставка — и подстанция вспыхнет, как спичка."
    main_character_thoughts "Странно. Макар не выглядел злодеем. Даже сейчас он больше напоминает затравленного зверя, чем хладнокровного саботажника. Но разве это оправдание?" 
    main_character_thoughts "Те реле, что он \"подкрутил\", могли убить людей. Или он действительно не понимал, что делает?.."
    
    image police_take_fake_security_guard_unzoomed:
        "act I/backgrounds/bg police_take_fake_security_guard.webp"
        zoom 3.0
        xanchor 0.5
        yanchor 0.5
        xpos 0.0
        ypos 0.0
        linear 10.0 xanchor 0.52 yanchor 0.15
    scene police_take_fake_security_guard_unzoomed
    main_character_thoughts "Алина, кажется, была неравнодушна к нему. Или, по крайней мере, доверяла." 
    main_character_thoughts "Теперь ей придётся разбирать последствия его работы — перепроверять каждую защиту, каждую схему. Хотя бы потому, что её собственная репутация теперь под ударом."
    main_character_thoughts "Надеюсь, она справится."
    
    image police_take_fake_security_guard_norm:
        "act I/backgrounds/bg police_take_fake_security_guard.webp"
        zoom 3.0
        xanchor 0.52
        yanchor 0.15
        xpos 0.0
        ypos 0.0
        linear 5.0 zoom 1.15 xanchor 0.0 yanchor 0.0
    scene police_take_fake_security_guard_norm
    main_character_thoughts "Тот тип, что связался с Макаром, сказал, что главное, чтобы он подкрутил и наше устройство, которое мы внедрили на подстанцию." 
    main_character_thoughts "Кто этот человек? Связан ли он с саботажем в нашем штабе? Неужели кто-то в штабе действительно сливает данные?"
    main_character_thoughts "В любом случае, Макар — лишь исполнитель. Настоящую угрозу ещё предстоит найти." 
    
    scene black with dissolve
    stop music fadeout 1.0
    main_character_thoughts "Надо связаться с Антоном Алексеевичем — пусть проверят всех, кто имел доступ к технической документации."
    
    play sound dialing_number
    main_character_thoughts "Абонент не в сети? Ладно. Приеду - сообщу лично. Надеюсь, с утренней проблемой уже разобрались."

    pause 2.0
    
    jump return_to_nti_after_substation