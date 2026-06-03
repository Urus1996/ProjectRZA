label return_to_nti_after_substation:
    scene bg nti_build at fullscreen with dissolve 
    play music track_1 fadein 1.0
    "Спустя полтора часа Вы добираетесь до штаба НТИ."
    play sound dialing_number
    
    main_character_thoughts "Антон Алексеевич всё ещё не в сети. Почему так? Здесь-то связь уже должна нормально ловить."
    
    scene bg nti_doors at fullscreen_option_5 with dissolve 
    main_character_thoughts "А? {w}Двери не открываются?" 
    main_character_thoughts "С чего вдруг? Рабочий день ещё не закончился."
    
    main_character_thoughts "А что скажут по вызывной панели?"
    
    play sound selector
    main_character "Э-э-э... Здравствуйте."
    call_panel "Говорите."
    
    main_character "Здравствуйте. Я работаю в этом штабе. Не подскажете, почему двери не открываются? Мне нужно внутрь зайти."
    
    call_panel "Введён строгий режим. Вход и выход доступен только тем, кто был одобрен начальством. Такой режим действует до получения соответствующих распоряжений."
    
    main_character_thoughts "Ситуация стала настолько серьёзной? Надо пойти к Антону Алексеевичу и выяснить, что происходит."
    
    play sound take_1
    "Вы достаёте свое удостоверение и показываете на камеру."
    main_character "Вот, пропустите. Меня точно должны были согласовать."
    
    call_panel "Подождите."
    call_panel "..."
    play sound selector
    call_panel "Проходите."
    play sound door_opening_2
    scene black with dissolve
    
    jump office_after_substation

label office_after_substation:
    "Проходясь по пустым корридорам штаба Вы направляетесь в кабинет директора."
    stop music fadeout 1.0
    scene bg karina_room at fullscreen with fade
    main_character_thoughts "Хм-м, Карины нет на месте. Наверное, она у шефа."
    play sound door_closing
    scene bg nti_director_room at fullscreen with fade
    transform resize_character_left_mirrored:
        xzoom -1.0
        zoom 0.8
        xalign 0.1
        yalign 1.0
    show karina norm at resize_character_left_mirrored with quick_dissolve
    show dmitry_alekseevich norm at resize_character_right

    play music dmitriy_alekseevich_theme
    
    main_character "Э-э-м-м... {w}Приветствую. А где Антон Алексеевич?"    
    
    dmitriy_alekseevich "Добрый день. Я вместо него."
    
    karina "Это Дмитрий Алексеевич, временно исполняющий обязанности директора корпорации НТИ."
    
    main_character "Исполняющий обязанности?.."
    main_character "Что произошло пока меня не было?"
    main_character "Карина, если Антона Алексеевича нет на месте, то разве не ты должна быть врио? Ты же заместитель."
    
    karina "У Антона Алексеевича не только я в заместителях. А у меня слишком большая загруженность, чтобы брать под контроль такую сложную ситуацию."
    
    dmitriy_alekseevich "Карина, я всё разъясню. Свяжись пока с инспекцией."
    
    karina "Да, Дмитрий Алексеевич."
    hide karina norm with quick_dissolve
    play sound door_closing
    transform resize_character_right_to_center:
        zoom 0.8
        xalign 0.9
        yalign 1.0
        linear 1.0 xalign 0.5
    show dmitry_alekseevich norm at resize_character_right_to_center
    
    dmitriy_alekseevich "Итак, у Вас наверняка есть вопросы. Постараюсь на них ответить."
    
    dmitriy_alekseevich "Через пару часов после Вашего отъезда Антон Алексеевич детально просматривал все записи с камер и сверял время с журналом событий." 
    dmitriy_alekseevich "Он занимался этим в одиночку, так как в связи с особой ситуацией опасно доверяться кому-то ещё. Видимо, он что-то нашел и отправился в нижние этажи." 
    dmitriy_alekseevich "Перед этим он связался со мной и сказал, что если что-то пойдет не так, то мне, как его заместителю, следует взять бразды правления на свои плечи."
    
    dmitriy_alekseevich "Через час, после того, как он отправился, связь с ним оборвалась. По камерам его след так же обрывается после его посещения серверной." 
    dmitriy_alekseevich "После этого мною было принято решение о введении строгого режима контрольно-пропускных пунктов штаба." 
    dmitriy_alekseevich "Никто не может покинуть здание до выяснения всех обстоятельств. Это гарантирует, что и наш саботажник отсюда не уйдет." 
    dmitriy_alekseevich "Вход доступен только тем нашим сотрудникам, кто задействован для проведения сегодняшних работ, чтобы не останавливать наши процессы." 
    dmitriy_alekseevich "Кроме того, я отправил запрос в инспекцию по расследованию аварий. Скоро нас должен посетить их специалист для оценки ситуации."
    
    main_character "Подождите, что значит «его след обрывается»? Вы отправлялись на поиски Антона Алексеевича?"
    
    dmitriy_alekseevich "Конечно. К тому же Татьяна Геннадьевна мониторила камеры лично и не смогла ничего обнаружить. Наверное, это лаги в видеокамерах." 
    dmitriy_alekseevich "Не мог же Антон Алексеевич уйти в какие-то секретные помещения? Поэтому я и ввел особый режим."
    
    dmitriy_alekseevich "Кстати, насколько я знаю, Вы были на подстанции «Юго-западная». Я посмотрел отчеты, там же произошел отказ защит? Это связано с нашим устройством?"
    
    "После моего рассказа директор узнал всё, что произошло на подстанции: {w}про Макара, {w}про состояние защит, {w}про того типа, который давал взятку Макару, {w}и про то, что этот он знал о нашей интеграции с подстанцией."
    
    dmitriy_alekseevich "Вот оно как. Я передам всё это инспектору, когда он придёт. Возможно, те события связаны с нашими." 
    dmitriy_alekseevich "Пока можете идти, но держите руку на пульсе. Через час встретимся здесь же, проведем совещание по дальнейшим действиям."
    
    main_character "Да, Дмитрий Алексеевич."
    play sound door_closing
    scene black with dissolve

    stop music fadeout 3.0

    pause 2.0
    
    jump office_corridor

label office_corridor:
    scene bg nti_corridor_near_to_dinner at fullscreen_option_5 with fade
    main_character_thoughts "Вот так поворот. Антон Алексеевич пропал, саботажника не нашли, система безопасности дает сбой."
    main_character_thoughts "Надо проверить резервный генератор." 
    main_character_thoughts "Он ведь не рассчитан на работу в течение суток при наших номинальных нагрузках: его должны заменить на следующей неделе."
    
    play sound rumbling_in_stomach
    main_character_thoughts "Ой."
    main_character_thoughts "М-м-м, надеюсь, особый режим не затронул столовую. С утра живот пустой."
    
    main_character_thoughts "О, да. {w}Уже вижу мой обед в виде..."

    $ special_case = True

    menu:
        "Пиццы":
            play music dreams
            scene white_bg with dissolve
            image pizza_image:
                "act I/backgrounds/bg pizza.webp"
                zoom 3.0
                xanchor 0.4
                yanchor 0.15
                xpos 0.0
                ypos 0.0
                linear 20.0 zoom 1.15 xanchor 0.0 yanchor 0.0
            scene pizza_image with dissolve
            main_character_thoughts "Эта горячая, только что вышедшая из печи пицца — корочка золотистая, хрустящая снаружи и нежная внутри, словно облако, ласкающее твои пальцы." 
            main_character_thoughts "На ней растекается тягучий, сливочный сыр, сверкающий янтарными лентами, которые тянутся так, что невозможно устоять перед соблазном." 
            main_character_thoughts "Сочный аромат свежих томатов наполняет воздух, смешиваясь с нотками базилика, словно приглашая тебя в гастрономический рай."
            main_character_thoughts "Каждый укус – это взрыв удовольствия, где хрустящая корка и тягучий сыр танцуют вместе с сочной начинкой, пробуждая самые сокровенные желания и заставляя слюнки невольно собираться в уголках рта."
        "Плова":
            play music dreams
            scene white_bg with dissolve
            image plov_image:
                "act I/backgrounds/bg plov.webp"
                zoom 3.0
                xanchor 0.35
                yanchor 0.12
                xpos 0.0
                ypos 0.0
                linear 20.0 zoom 1.15 xanchor 0.0 yanchor 0.0
            scene plov_image with dissolve
            main_character_thoughts "Это ароматное путешествие в мир восточной сказки." 
            main_character_thoughts "Каждое зернышко риса в нём словно маленькое солнышко, пропитанное золотистым маслом." 
            main_character_thoughts "В воздухе витает манящий запах тмина и кориандра, перемешанный с нотками чеснока и сладкой моркови." 
            main_character_thoughts "Мясо — нежное, словно тающее во рту, покрытое хрустящей аппетитной корочкой, от которой веет терпким и чуть пряным ароматом." 
            main_character_thoughts "Когда ложка погружается в эту россыпь, рис мягко шелестит, раскрываясь тонкой сладостью и глубиной специй, а кусочки мяса словно маленькие сокровища, дарящие полноту вкуса и теплоту." 
        "Котлетки с пюрешкой":
            play music dreams
            scene white_bg with dissolve
            image ris_and_kotleta_image:
                "act I/backgrounds/bg kotletka_with_pureshka.webp"
                zoom 3.0
                xanchor 0.35
                yanchor 0.12
                xpos 0.0
                ypos 0.0
                linear 20.0 zoom 1.15 xanchor 0.0 yanchor 0.0
            scene ris_and_kotleta_image with dissolve
            main_character_thoughts "О это нежное, как облако, пюре — белоснежное, воздушное, словно свежий снег на рассвете." 
            main_character_thoughts "Оно мягко обволакивает ложку, обещая тепло и уют с каждым прикосновением к языку." 
            main_character_thoughts "Котлетка в золотистой корочке блестит от капелек горячего сока, а внутри скрывается сочное, ароматное мясо, насыщенное пряными нотками и щепоткой свежей зелени."
            main_character_thoughts "Когда котлетка встречается с пюре, их вкусы сливаются в нежнейший танец, где каждая крошка тает на языке, вызывая волну наслаждения и бесконечное желание добавить ещё одну порцию." 
            main_character_thoughts "Такое блюдо — как обнимашка в холодный вечер, согревающее душу и желудок одновременно." 
    
    stop music
    play sound record_scratch
    scene bg dinner_kassirsha at fullscreen_option_2
    kassirsha "А? {w}Не, Вы поздно пришли. У нас только солянка осталась." 
    scene bg solyanka at fullscreen_option_2
    play sound plate_slide
    kassirsha "Во, держите, на здоровье." 
    kassirsha "И да. {w}С Вас двести рублей."
    
    main_character "Спасибо."
    
    main_character_thoughts "Ну, хотя бы с голода не умру."
    
    jump dining_room

label dining_room:
    scene bg dinner_room at fullscreen_option_2 with dissolve
    main_character_thoughts "О, кажется, вижу ребят. Только они почему-то в разных сторонах столовки сидят." 
    main_character_thoughts "К кому бы подсесть?"
    
    $ special_case = True

    menu:
        "Подсесть к Карине":
            jump podsest_k_karine
        "Подсесть к Максу":
            jump podsest_k_maksu

label podsest_k_karine:
    scene bg dinner_table
    play sound take_chair
    play music karina_theme fadein 1.0
    
    transform resize_character_for_table:
        zoom 0.8
        xalign 0.5
        yalign -0.3

    show karina norm at resize_character_for_table
    transform front_object:
        xpos 0.005
        ypos 0.59
        zoom 1.48
    show part_of_dinner_table at front_object zorder 100
    
    main_character "Можно к тебе?"
    
    karina "Конечно. Ты же знаешь, я всегда рада компании."
    
    main_character "Как ты держишься? Сегодняшний день... мягко говоря, непростой."
    hide karina norm
    show karina unhappy at resize_character_for_table zorder 50 with quick_dissolve 
    
    karina "Если честно, я даже не успела осознать всё, что произошло. Антон Алексеевич пропал, Дмитрий Алексеевич взял управление..."
    karina "А я всё ещё перебираю бумаги, будто от этого что-то изменится."
    
    main_character "Ты же его заместитель. Разве не должна была ты занять его место?"
    
    karina "У Дмитрия Алексеевича больше опыта в кризисных ситуациях. А я..." 
    karina "Я лучше справляюсь с тем, чтобы держать всё в порядке, а не принимать жёсткие решения."
    
    main_character "Но ты же буквально координируешь весь штаб."
    
    hide karina unhappy
    show karina norm at resize_character_for_table zorder 50 with quick_dissolve 
    karina "Хах, координировать — это одно. А вот принимать решения, от которых зависят жизни..." 
    hide karina norm
    show karina unhappy at resize_character_for_table zorder 50 with quick_dissolve 
    karina "Я не уверена, что готова к такому."
    
    main_character "Антон Алексеевич тебе доверял. И не просто так."
    
    karina "Хочешь знать, что меня больше всего пугает? Что он мог оставить нам подсказку, а я её пропустила." 
    karina "Ведь это моя работа — замечать детали."
    
    main_character "Ты не одна. Мы разберёмся."
    
    hide karina unhappy
    show karina norm at resize_character_for_table zorder 50 with quick_dissolve 
    karina "Знаешь, я верю, что мы справимся. Да, ситуация сложная — генератор, подстанция, теперь пропажа Антона Алексеевича..." 
    karina "Но у нас есть все ресурсы, чтобы всё исправить."
    
    main_character "Ты правда так уверена?"
    
    karina "А как иначе? Если мы сами не верим в успех, то кто поверит?" 
    karina "Да, система защиты дала сбой. Но это не конец — это повод сделать её лучше." 
    karina "И нам самим стать лучше."
    
    main_character "Ты говоришь, будто уже видишь решение."
    
    karina "Потому что оно есть. Благодаря тебе разобрались с виновником на подстанции — значит, разберёмся и с нашим саботажником." 
    karina "А я могу тебя скоординировать о его следах, если что-то заметят в наших отделах." 
    karina "Мы хорошая команда, правда?"
    
    main_character "С тобой — бесспорно."
    
    hide karina norm
    show karina look at resize_character_for_table zorder 50 with quick_dissolve 
    karina "У нас есть еще немного свободного времени." 

    karina "Тогда подкрепись и скажи, как ты относишься к тому, чтобы..." 
    hide karina look
    show karina norm at resize_character_for_table zorder 50 with quick_dissolve 
    karina "Сыграть в БЛЭКАУТ?"
    karina "На том столе кто-то настолку оставил. Могу принести."
    
    menu:
        "Погнали!":
            karina "Ура-ура! Начинаем!"
            call blackout_with_character(name_of_opponent = "Карина") from _call_blackout_with_character
        "Так в неё долго играть. Может как-нибудь в другой раз?":
            karina "Ну ладно. Тогда в другой раз."
            karina "Кушай, давай."
            if voltage_skachki_true:
                scene black with dissolve
                pause 2.0
                jump good_karina_dining_room
            else:
                scene black with dissolve
                pause 2.0
                jump bad_karina_dining_room

label podsest_k_maksu:
    play music maks_theme
    play sound take_chair
    scene bg dinner_table
    
    transform resize_character_for_table:
        zoom 0.8
        xalign 0.5
        yalign -0.3

    show maks norm at resize_character_for_table
    transform front_object:
        xpos 0.005
        ypos 0.59
        zoom 1.48
    show part_of_dinner_table at front_object zorder 100
    main_character "Место свободно?"
    
    maks "Для тебя - всегда. Только смотри не пролей свою солянку. У меня тут схемы на руках."
    
    main_character "Как ты умудряешься есть среди всех этих схем?"
    maks "Спецподготовка! В универе научился: левый глаз следит за расчетами, правый - за хлебом. Хотя сегодня даже я не в настроении для еды."
    
    main_character "Думаешь о генераторе?"
    maks "Генератор - ерунда. Его мы починим." 
    hide maks norm
    show maks sad at resize_character_for_table zorder 50 with quick_dissolve 
    maks "А вот Антон Алексеевич..." 
    hide maks sad
    show maks norm at resize_character_for_table zorder 50 with quick_dissolve
    maks "Он перед исчезновением что-то искал в серверной. Говорил, что там может быть ответ."
    
    main_character "Он тебе что-то конкретное говорил?"
    maks "Видел, как он лихорадочно перебирал логи." 
    maks "Просил только проверить журналы доступа к испытательному полигону за последний месяц."
    
    main_character "И что ты нашел?"
    maks "Ничего!" 
    maks "У меня и так три проекта на руках, бригада работников, которая вечно теряет инструменты, а теперь ещё и шеф пропал..." 
    hide maks norm
    show maks sad at resize_character_for_table zorder 50 with quick_dissolve 
    maks "Блин. Мне неприятно, когда не могу ничего исправить."
    
    main_character "М-да, а раньше всё было проще..."
    
    hide maks sad
    show maks norm at resize_character_for_table zorder 50 with quick_dissolve
    maks "Ну нет! Тогда было в десять раз сложнее! Просто сейчас тебе не хватает..." 
    "Макс протягивает Вам шоколадку."
    maks "...глюкозы для мозгов! Вот, держи."
    
    main_character "Ты серьёзно думаешь, что шоколадка решит..."
    
    maks "Абсолютно серьёзно!" 
    maks "Смотри: мы знаем, где искал шеф — серверная." 
    maks "У нас есть доступ к журналам, если он там что-то нашел, то и мы найдем." 
    maks "У нас есть ты — лучший работник в корпорации." 
    maks "Все три составляющие успешного успеха."
    
    main_character "В общем, да. Ты прав... Просто всё это так внезапно..."
    
    maks "Слушай, если нужна будет какая-то помощь - обращайся. Могу в крайнем случае тебе людей выделить." 
    maks "А там глядишь — и шеф объявится."
    
    main_character "Спасибо, Макс."
    
    maks "Вот это настрой!" 
    maks "Но сначала подкрепись. Даже самая надежная защита не работает без питания."  

    maks "Кстати, {w}у меня к тебе вопрос."
    
    main_character "Да?"
    
    maks "Может..." 
    hide maks norm
    show maks look_right at resize_character_for_table zorder 50 with dissolve 
    pause 0.7
    hide maks look_right
    show maks look_left at resize_character_for_table zorder 50 with dissolve 
    pause 0.7
    hide maks look_left
    show maks norm at resize_character_for_table zorder 50 with dissolve
    maks "Сыграем в БЛЭКАУТ?"
    maks "Я заметил вон на том столе настолку. Давно в неё не играли."
    
    menu:
        "Погнали!":
            maks "Вот это настрой! Погнали!"
            call blackout_with_character(name_of_opponent = "Макс") from _call_blackout_with_character_1
        "Так в неё долго играть. Может как-нибудь в другой раз?":
            maks "Ну ладно. Тогда в другой раз."
            if voltage_skachki_true:
                scene black with dissolve
                pause 1.0
                jump good_maks_dining_room
            else:
                scene black with dissolve
                pause 1.0
                jump bad_maks_dining_room

label blackout_maks_win:
    play music maks_theme
    scene bg dinner_table
    
    transform resize_character_for_table:
        zoom 0.8
        xalign 0.5
        yalign -0.3

    show maks norm at resize_character_for_table
    transform front_object1:
        xpos 0.01
        ypos 0.45
        zoom 1.5
    show part_of_dinner_table_blackout at front_object1 zorder 100
    maks "Е-е-е, победа!"
    maks "Но ты тоже красава."
    main_character "Я ещё отыграюсь, не переживай."
    maks "Да-а-а..."
    maks "Ну, ладно. Пора работать. Погнали?"
    main_character "Да."

    stop music fadeout 1.0
    if voltage_skachki_true:
        jump good_maks_dining_room
    else:
        jump bad_maks_dining_room

label blackout_maks_lose:
    play music maks_theme
    scene bg dinner_table
    
    transform resize_character_for_table:
        zoom 0.8
        xalign 0.5
        yalign -0.3

    show maks norm at resize_character_for_table
    transform front_object1:
        xpos 0.01
        ypos 0.45
        zoom 1.5
    show part_of_dinner_table_blackout at front_object1 zorder 100
    maks "А ты красава."
    main_character "Просто нужные карты вовремя попадались."
    maks "Да-а-а..."
    maks "Ну, ладно. Пора работать. Погнали?"
    main_character "Да."

    stop music fadeout 1.0
    if voltage_skachki_true:
        jump good_maks_dining_room
    else:
        jump bad_maks_dining_room

label blackout_maks_draw:
    play music maks_theme
    scene bg dinner_table
    
    transform resize_character_for_table:
        zoom 0.8
        xalign 0.5
        yalign -0.3

    show maks norm at resize_character_for_table
    transform front_object1:
        xpos 0.01
        ypos 0.45
        zoom 1.5
    show part_of_dinner_table_blackout at front_object1 zorder 100
    maks "Получается, что наши силы равны."
    main_character "Получается, так."
    maks "Да-а-а..."
    maks "Ну, ладно. Пора работать. Погнали?"
    main_character "Да."

    stop music fadeout 1.0
    if voltage_skachki_true:
        jump good_maks_dining_room
    else:
        jump bad_maks_dining_room

label blackout_maks_exit:
    play music maks_theme
    scene bg dinner_table
    
    transform resize_character_for_table:
        zoom 0.8
        xalign 0.5
        yalign -0.3

    show maks norm at resize_character_for_table
    transform front_object1:
        xpos 0.01
        ypos 0.45
        zoom 1.5
    show part_of_dinner_table_blackout at front_object1 zorder 100
    maks "Серьёзно? Даже не разыгрались."
    main_character "У меня же через 10 минут встреча с Дмитрием Алексеевичем. Он меня уже заждался, наверное."
    maks "Ну, ладно. Тогда погнали?"
    main_character "Да."

    stop music fadeout 1.0
    if voltage_skachki_true:
        jump good_maks_dining_room
    else:
        jump bad_maks_dining_room

label blackout_karina_win:
    scene bg dinner_table
    play music karina_theme fadein 1.0
    
    transform resize_character_for_table:
        zoom 0.8
        xalign 0.5
        yalign -0.3

    show karina norm at resize_character_for_table
    transform front_object1:
        xpos 0.01
        ypos 0.45
        zoom 1.5
    show part_of_dinner_table_blackout at front_object1 zorder 100
    karina "Ура-а-а, я победила!"
    main_character "Видно, что ты уже руку набила."
    karina "Да, в своё время я долго в БЛЭКАУТ играла."
    karina "Ну ладно, пойдём уже?"
    main_character "Пошли."

    stop music fadeout 1.0
    if voltage_skachki_true:
        jump good_karina_dining_room
    else:
        jump bad_karina_dining_room

label blackout_karina_lose:
    scene bg dinner_table
    play music karina_theme fadein 1.0
    
    transform resize_character_for_table:
        zoom 0.8
        xalign 0.5
        yalign -0.3

    show karina norm at resize_character_for_table
    transform front_object1:
        xpos 0.01
        ypos 0.45
        zoom 1.5
    show part_of_dinner_table_blackout at front_object1 zorder 100
    karina "Везёт же тебе!"
    main_character "Просто тебе карты не те попадались."
    karina "Вот-вот, скоро вызову тебя на реванш."
    karina "Ну ладно, пойдём уже?"
    main_character "Пошли."

    stop music fadeout 1.0
    if voltage_skachki_true:
        jump good_karina_dining_room
    else:
        jump bad_karina_dining_room

label blackout_karina_draw:
    scene bg dinner_table
    play music karina_theme fadein 1.0
    
    transform resize_character_for_table:
        zoom 0.8
        xalign 0.5
        yalign -0.3

    show karina norm at resize_character_for_table
    transform front_object1:
        xpos 0.01
        ypos 0.45
        zoom 1.5
    show part_of_dinner_table_blackout at front_object1 zorder 100
    karina "Ха-ха-ха, я почти победила!"
    main_character "Или я. Пятьдесят на пятьдесят."
    karina "Мы это ещё обсудим."
    karina "Ну что, пойдём уже?"
    main_character "Пошли."

    stop music fadeout 1.0
    if voltage_skachki_true:
        jump good_karina_dining_room
    else:
        jump bad_karina_dining_room

label blackout_karina_exit:
    scene bg dinner_table
    play music karina_theme fadein 1.0
    
    transform resize_character_for_table:
        zoom 0.8
        xalign 0.5
        yalign -0.3

    show karina norm at resize_character_for_table
    transform front_object1:
        xpos 0.01
        ypos 0.45
        zoom 1.5
    show part_of_dinner_table_blackout at front_object1 zorder 100
    karina "Уже не хочешь? Ну ладно, тогда расходимся."
    main_character "Да, Дмитрий Алексеевич меня уже заждался, наверное."

    stop music fadeout 1.0
    if voltage_skachki_true:
        jump good_karina_dining_room
    else:
        jump bad_karina_dining_room

label good_karina_dining_room:
    scene bg nti_corridor_near_to_dinner at fullscreen_option_5 with fade
    show karina norm at resize_character
    karina "Хорошо посидели. Если что-то нужно будет, то ты пиши или звони, хорошо?"
    
    main_character "Хорошо, я это учту. Хорошего дня!"
    
    karina "И тебе!"

    hide karina norm with dissolve
    
    main_character_thoughts "Так, теперь мне пора вернуться к Дмитрию Алексеевичу."
    
    jump director_office_after_dinner

label bad_karina_dining_room:
    $ karina_damaged = True

    image norm_bg = im.MatrixColor("act I/backgrounds/bg nti_corridor_near_to_dinner.webp", [
        1.0, 0.0, 0.0, 0.0, 0.0,
        0.0, 1.0, 0.0, 0.0, 0.0,
        0.0, 0.0, 1.0, 0.0, 0.0,
        0.0, 0.0, 0.0, 1.0, 0.0
    ])

    scene black with dissolve
    scene norm_bg at fullscreen_option_5 with dissolve

    image bright_bg = im.MatrixColor("act I/backgrounds/bg nti_corridor_near_to_dinner.webp", [
        1.5, 0.0, 0.0, 0.0, 0.0,
        0.0, 1.5, 0.0, 0.0, 0.0,
        0.0, 0.0, 1.5, 0.0, 0.0,
        0.0, 0.0, 0.0, 1.0, 0.0
    ])

    show karina norm at resize_character zorder 100
    karina "Хорошо посидели. Если что-то нужно будет, то ты пиши или звони, хорошо?"
    
    main_character "Хорошо, я это учту. Хорошего дня!"

    stop music fadeout 0.5
    
    karina "И тебе!"
    
    play sound current_fault

    image karina_surprised_bright = im.MatrixColor("karina surprised.webp", [
        1.5, 0.0, 0.0, 0.0, 0.0,
        0.0, 1.5, 0.0, 0.0, 0.0,
        0.0, 0.0, 1.5, 0.0, 0.0,
        0.0, 0.0, 0.0, 1.0, 0.0
    ])
    show karina_surprised_bright at resize_character zorder 100 with quick_dissolve

    pause 0.05
    show bright_bg at fullscreen_option_5 zorder 50 with dissolve
    pause 0.05
    show karina surprised at resize_character zorder 101 with quick_dissolve
    show norm_bg at fullscreen_option_5 zorder 51 with dissolve
    pause 0.05
    show karina_surprised_bright at resize_character zorder 102 with quick_dissolve
    show bright_bg at fullscreen_option_5 zorder 52 with dissolve
    pause 0.05
    show karina surprised at resize_character zorder 103 with quick_dissolve
    show norm_bg at fullscreen_option_5 zorder 53 with dissolve
    pause 0.05
    
    karina "..."
    
    main_character "..."
    
    play sound zvuk_vzryva

    scene black

    pause 3

    image blurred_bg = im.Blur("act I/backgrounds/bg damaged_corridor_karina.webp", 11)

    scene blurred_bg at fullscreen_option_2 with dissolve
    play sound deafening_in_ears

    main_character_thoughts "Что это было?.."

    transform fullscreen_option_2_zoomed_for_blured:
        zoom 1.17
        xalign 0
        yalign 0
        linear 1.0 zoom 1.5 xalign 0.8 yalign 1.05

    transform fullscreen_option_2_zoomed:
        zoom 1.5
        xalign 0.8
        yalign 1.05

    show blurred_bg at fullscreen_option_2_zoomed_for_blured with dissolve

    pause 1.0

    show bg damaged_corridor_karina at fullscreen_option_2_zoomed with dissolve

    main_character_thoughts "А?.."

    play sound heartbeat
    
    main_character_thoughts "Карина..."

    "Вы слышите гулкие голоса сотрудников штаба."
    
    "В медкабинет её!"
    
    "Есть аптечка?!"

    transform fullscreen_option_2_unzoomed:
        zoom 1.5
        xalign 0.8
        yalign 1.05
        linear 1.0 zoom 1.17 xalign 1 yalign 1

    show bg damaged_corridor_karina at fullscreen_option_2_unzoomed

    transform maks_close_coming:
        zoom 1.1
        xalign -0.9
        yalign 1.1
        linear 0.5 zoom 1.1 xalign 0 yalign 0

    play sound stones_steps

    show maks close at maks_close_coming with quick_dissolve
    
    maks "Ты как? В порядке?"
    
    main_character "Да, я в порядке, вроде. У меня просто ушиб из-за падения. Надо перевести дух."
    
    maks "Вроде ни царапинки на тебе. Мы сейчас Карину в медпункт отправим." 
    maks "Ты пока отсидись здесь, потом зайдем за тобой."
    maks "Либо дай потом знать, если всё-таки куда-то пойдёшь."
    
    main_character "А... Ага. Хорошо."

    scene black with dissolve
    
    "Карину положили на носилки, и все ушли."
    
    jump flashback_voltage_skachki_false

label flashback_voltage_skachki_false:
    "Вы остались лежать в корридоре, пока полностью не пришли в себя."

    scene bg damaged_corridor at fullscreen_option_2 with dissolve
    
    main_character_thoughts "Хм-м-м, вспыхнул электрощиток. А перед этим..." 
    main_character_thoughts "Мерцание света. Как будто напряжение повысилось..." 
    main_character_thoughts "Повысилось напряжение..."
    
    image grayscale_bg = im.MatrixColor("act I/backgrounds/bg nti_director_room.webp", [
        0.299, 0.587, 0.114, 0.0, 0.0,
        0.299, 0.587, 0.114, 0.0, 0.0,
        0.299, 0.587, 0.114, 0.0, 0.0,
        0.0,   0.0,   0.0,   1.0, 0.0
    ])

    scene grayscale_bg at fullscreen with dissolve

    image anton_alekseevich_happy_grayscale = im.MatrixColor("anton_alekseevich happy.webp", [
        0.299, 0.587, 0.114, 0.0, 0.0,
        0.299, 0.587, 0.114, 0.0, 0.0,
        0.299, 0.587, 0.114, 0.0, 0.0,
        0.0,   0.0,   0.0,   1.0, 0.0
    ])

    show anton_alekseevich_happy_grayscale at resize_character with quick_dissolve
    anton_alekseevich "А, еще кое-что." 
    anton_alekseevich "Этой ночью были зафиксированы скачки напряжения в нескольких отделах. Не знаешь с чем это может быть связано?"

    if voltage_skachki_false_APV_cause:
        main_character "Скорее всего, АПВ барахлит: Макс говорил, что в его модели в ЦДЭС почему-то неуспешное АПВ приводит к повышению напряжения в узлах."
        main_character "Наверное, с этим как-то связано."
        anton_alekseevich "А-а-а, ну..."
        anton_alekseevich "Ты тогда скажи ему, чтобы он там у себя АПВ подкрутил нормально. Нам эти скачки во время испытаний не хотелось бы наблюдать."
    elif voltage_skachki_false_SV_cause:
        main_character "Видимо, кто-то опять из эксплуатационного отдела прогоняет SV-потоки через общую сеть." 
        main_character "Вот эти напряжения в потоках и повышают кратковременно номинальное напряжение."
        anton_alekseevich "А-а-а, ну..."
        anton_alekseevich "Я тогда звякну им, чтобы прекратили. Нам эти скачки во время испытаний не хотелось бы наблюдать."

    jump after_flashback_voltage_skachki_false

label after_flashback_voltage_skachki_false:
    scene bg damaged_corridor at fullscreen_option_2 with dissolve
    
    main_character_thoughts "Нет... Дело было не в этом."
    
    if voltage_skachki_false_APV_cause:
        main_character_thoughts "Макс рассказывал про симулятор, в котором он работает. То, что он говорил, относится к его модели в том симуляторе."
        main_character_thoughts "Он никак не воздействует на нашу проводку."
    elif voltage_skachki_false_SV_cause:
        main_character_thoughts "Какие SV-потоки?!"
        main_character_thoughts "Они же вообще по кабелям связи передаются, а не по силовым проводам."

    main_character_thoughts "О чём я только..." 
    main_character_thoughts "А Антон Алексеевич поверил мне на слово." 
    
    if karina_damaged:
        main_character_thoughts "Карина пострадала по моей вине..."
    elif maks_damaged:
        main_character_thoughts "Макс пострадал по моей вине..."
    
    main_character_thoughts "..."

    main_character_thoughts "Не время себя упрекать, от этого лучше не станет. Нужно собраться и с этого момента быть внимательнее."
    
    main_character_thoughts "Итак, к Дмитрию Алексеевичу."

    scene black with quick_dissolve

    "Вы встаёте и как ни в чём не бывало идёте дальше."
    
    jump director_office_after_dinner

label good_maks_dining_room:
    scene bg nti_corridor_near_to_dinner at fullscreen_option_5 with fade
    show maks norm at resize_character

    maks "Ну ладно. Давай."
    
    main_character "Давай."

    hide maks with dissolve
    
    main_character_thoughts "Так, теперь мне пора вернуться к Дмитрию Алексеевичу."

    scene black with dissolve

    stop music fadeout 3.0
    pause 3.0
    
    jump director_office_after_dinner

label bad_maks_dining_room:
    stop music fadeout 1.0

    $ maks_damaged = True

    image norm_bg = im.MatrixColor("act I/backgrounds/bg nti_corridor_near_to_dinner.webp", [
        1.0, 0.0, 0.0, 0.0, 0.0,
        0.0, 1.0, 0.0, 0.0, 0.0,
        0.0, 0.0, 1.0, 0.0, 0.0,
        0.0, 0.0, 0.0, 1.0, 0.0
    ])

    scene black with dissolve
    scene norm_bg at fullscreen_option_5 with dissolve

    image bright_bg = im.MatrixColor("act I/backgrounds/bg nti_corridor_near_to_dinner.webp", [
        1.5, 0.0, 0.0, 0.0, 0.0,
        0.0, 1.5, 0.0, 0.0, 0.0,
        0.0, 0.0, 1.5, 0.0, 0.0,
        0.0, 0.0, 0.0, 1.0, 0.0
    ])

    show maks norm at resize_character zorder 100

    maks "Ну что, если надо будет что-то сделать, то я буду у себя."
    
    main_character "Принято, спасибо. Давай."
    
    maks "Давай."
    
    play sound current_fault volume 0.2

    image maks_surprised_bright = im.MatrixColor("maks surprised.webp", [
        1.5, 0.0, 0.0, 0.0, 0.0,
        0.0, 1.5, 0.0, 0.0, 0.0,
        0.0, 0.0, 1.5, 0.0, 0.0,
        0.0, 0.0, 0.0, 1.0, 0.0
    ])
    show maks_surprised_bright at resize_character zorder 100 with quick_dissolve

    pause 0.05
    show bright_bg at fullscreen_option_5 zorder 50 with dissolve
    pause 0.05
    show maks surprised at resize_character zorder 101 with quick_dissolve
    show norm_bg at fullscreen_option_5 zorder 51 with dissolve
    pause 0.05
    show maks_surprised_bright at resize_character zorder 102 with quick_dissolve
    show bright_bg at fullscreen_option_5 zorder 52 with dissolve
    pause 0.05
    show maks surprised at resize_character zorder 103 with quick_dissolve
    show norm_bg at fullscreen_option_5 zorder 53 with dissolve
    pause 0.05
    
    maks "..."
    
    main_character "..."
    
    play sound zvuk_vzryva

    scene black

    pause 3

    image blurred_bg = im.Blur("act I/backgrounds/bg damaged_corridor_maks.webp", 11)

    scene blurred_bg at fullscreen_option_2 with dissolve
    play sound deafening_in_ears
    
    main_character_thoughts "Что это было?.."

    transform fullscreen_option_2_zoomed_for_blured:
        zoom 1.17
        xalign 0
        yalign 0
        linear 1.0 zoom 1.5 xalign 0.8 yalign 1.00

    transform fullscreen_option_2_zoomed:
        zoom 1.5
        xalign 0.8
        yalign 1.05

    show blurred_bg at fullscreen_option_2_zoomed_for_blured with dissolve

    pause 1.0

    show bg damaged_corridor_maks at fullscreen_option_2_zoomed with dissolve

    main_character_thoughts "А?..."
    
    play sound heartbeat
    
    main_character_thoughts "Макс..."

    "Вы слышите гулкие голоса сотрудников штаба."
    
    "В медкабинет его!"

    "Есть аптечка?!"

    transform fullscreen_option_2_unzoomed:
        zoom 1.5
        xalign 0.8
        yalign 1.05
        linear 1.0 zoom 1.17 xalign 1 yalign 1

    show bg damaged_corridor_maks at fullscreen_option_2_unzoomed

    transform karina_close_coming:
        zoom 1.1
        xalign -0.9
        yalign 1.1
        linear 0.5 zoom 1.1 xalign 0 yalign 0

    play sound stones_steps

    show karina close at karina_close_coming with quick_dissolve
    
    karina "Ты в порядке? Скажи что-нибудь!"
    
    main_character "Да, я в порядке, вроде. У меня просто ушиб из-за падения. Надо перевести дух."
    
    karina "Повезло же тебе! Мы сейчас Макса в медпункт отправим." 
    karina" Ты посиди пока здесь, вот выпей."

    "Карина передаёт Вам стакан воды."
    
    main_character "А... Ага. Спасибо."

    scene black with dissolve
    
    "Макса положили на носилки, и все ушли"

    jump flashback_voltage_skachki_false

label director_office_after_dinner:
    play music dmitriy_alekseevich_theme fadein 0.5
    play sound door_closing
    scene bg nti_director_room at fullscreen with fade
    transform resize_character_at_right:
        xalign 1.0
        yalign 9.55
        zoom 0.99

    show tatyana_georgeevna norm at resize_character_at_right
    transform resize_character_for_dmitry_alekseevich:
        zoom 0.8
        xalign 0.55
        yalign 1.0
    show dmitry_alekseevich norm at resize_character_for_dmitry_alekseevich
    
    transform resize_character_at_left:
        xalign 0.0
        yalign 1.0
        zoom 0.95
    show sofonof norm at resize_character_at_left

    main_character "Дмитрий Алексеевич, как говорили, встретились через час."
    
    main_character "А Вы, должно быть..."
    
    sofonov "Здравствуйте. Андрей Борисович Софонов, инспектор по расследованию аварий." 
    sofonov "Меня отправили сюда в связи с тем, что ваша ситуация… {w}нестандартна." 
    sofonov "Отказ генератора, сбой на подстанции, пропажа директора. И, как я понимаю, всё это — не случайность." 
    sofonov "В штабе НТИ есть саботажник. Возможно, не один..." 
    sofonov "За время своей работы я видел достаточно, чтобы понимать: ошибки в энергетике не прощают." 
    sofonov "Одно неверное решение — и последствия могут быть необратимы."
    
    sofonov "Не хочу читать нотации, но если мы будем действовать хаотично — люди пострадают." 
    sofonov "Возможно, уже пострадали. Поэтому прошу вас действовать без импровизаций, а согласно протоколу."
    
    dmitriy_alekseevich "Как видите, Андрей Борисович уже во всём в курсе." 
    dmitriy_alekseevich "Он оценит наши действия по предотвращению развития ситуации, а также расследует обстоятельства, предшествовавшие аварии, и официально установит её причины." 
    show dmitry_alekseevich look_left at resize_character_for_dmitry_alekseevich with quick_dissolve
    dmitriy_alekseevich "Но можете быть уверены, Андрей Борисович, наш персонал точно не мог стать такой причиной."
    show dmitry_alekseevich look_right at resize_character_for_dmitry_alekseevich with quick_dissolve
    
    dmitriy_alekseevich "Татьяна Геннадьевна, вы выполнили моё поручение?"
    
    tatyana_gennadievna "Да, Дмитрий Алексеевич. Я включила глушилки. Отныне связь НТИ с внешним миром оборвана, в том числе и сотовая связь внутри штаба. Работает только локальная сеть."
    
    main_character "Что? Разве это так необходимо?"

    show dmitry_alekseevich norm at resize_character_for_dmitry_alekseevich with quick_dissolve
    
    dmitriy_alekseevich "Нам нужно заморозить текучку информации. Так мы отрежем нашего саботажника от его заказчика, и он не сможет найти лазейку, чтобы скрыться от нас."
    
    main_character "А если нам нужно будет оперативно связаться друг с другом?"
    
    tatyana_gennadievna "Вам всем, и Вам, Андрей Борисович, я выдаю рации. Мы их настроили, и теперь они работают на частоте нашего штаба." 
    tatyana_gennadievna "Также несколько раций я выдам всем начальникам наших отделов." 

    hide sofonof norm with quick_dissolve
    transform resize_character_at_left_option_2:
        xalign 0.0
        yalign 1.2
        zoom 0.8
    show sofonof writing at resize_character_at_left_option_2 with quick_dissolve
    play sound writing_in_note volume 2.0

    tatyana_gennadievna "Пользуйтесь только своей рацией и никому её не передавайте, чтобы всегда быть на связи." 
    tatyana_gennadievna "И не засоряйте эфир, вещайте только важную информацию, которая касается всех, либо в случае, если кому-то из нас понадобится срочная помощь."
    
    transform resize_character_at_right_2:
        xalign 1.0
        yalign 10.9
        zoom 0.99

    show tatyana_georgeevna getting at resize_character_at_right_2 with quick_dissolve
    play sound take_1

    "Татьяна Геннадьевна вручает Вам рацию."
    show tatyana_georgeevna norm at resize_character_at_right with quick_dissolve
    
    dmitriy_alekseevich "Не волнуйтесь. Уверен, к вечеру уже всё закончится и все пойдут домой." 
    dmitriy_alekseevich "Так, теперь." 
    dmitriy_alekseevich "Как мы знаем, сейчас мы питаемся от резервного генератора. Нужно знать, сколько он ещё продержится." 
    dmitriy_alekseevich "В связи с введенным мною режимом, дежурная бригада не была допущена к работам." 
    dmitriy_alekseevich "Поэтому Вы сейчас отправляйтесь в резервный генераторный отдел и сообщите о его состоянии. Сообщите именно по рации."
    
    dmitriy_alekseevich "Мы с Андреем Борисовичем пока останемся здесь, нам надо разобрать пару вопросов." 
    hide sofonof writing with quick_dissolve
    transform resize_character_at_left:
        xalign 0.0
        yalign 1.0
        zoom 0.95
    show sofonof norm at resize_character_at_left with quick_dissolve
    dmitriy_alekseevich "Всё?" 
    dmitriy_alekseevich "За работу."

    main_character "Как скажете."
    
    scene black with dissolve

    stop music fadeout 2.0
    pause 2.0

    if maks_damaged or karina_damaged:
        jump office_corridor_after_bad_event
    else:
        jump reserve_generator
            
label office_corridor_after_bad_event:
    if maks_damaged:
        main_character_thoughts "Видимо, они еще не в курсе, что случилось с Максом."
    else:
        main_character_thoughts "Видимо, они еще не в курсе, что случилось с Кариной."

    main_character_thoughts "Ну ладно, мне не за чем нагнетать атмосферу. Скоро сами всё узнают."

    scene bg nti_corridor_near_to_dinner_destroy at fullscreen_option_2 with dissolve
    
    main_character_thoughts "Мда, ну и взрыв был. Чудо, что мне не сильно досталось."
    if maks_damaged:
        main_character_thoughts "В отличие от Макса."
        main_character_thoughts "Наверное, стоит навестить его. Генератор может подождать."
    else:
        main_character_thoughts "В отличие от Карины."
        main_character_thoughts "Наверное, стоит навестить её. Генератор может подождать."
    
    $ special_case = True

    menu:
        "Пойти к генератору":
            scene black with dissolve
            jump reserve_generator
        "Пойти в медкабинет":
            jump medcabinet

label reserve_generator:
    main_character_thoughts "М-м-м, теперь сам инспектор пришел следить за нами." 
    main_character_thoughts "Нельзя упасть в грязь лицом, иначе всю нашу корпорацию расформируют." 
    main_character_thoughts "Нельзя этого допустить, какой бы угроза ни была."
    
    main_character_thoughts "И теперь с ребятами связаться нельзя, только по рации. А это значит, что мой разговор будут слышать все, кто настроен на нашу частоту." 
    main_character_thoughts "Надо бы не забыть про такой нюанс..."
    
    main_character_thoughts "Итак, резервный генераторный отдел находится на этих этажах. Я уже близко."

    scene bg reserve_generator_panel at fullscreen_option_2 with fade

    play music problem_solving volume 0.35
    
    "Вы достаёте рацию."
    main_character "Я у панели управления резервным генератором. Начинаю осмотр показаний."
    
    main_character_thoughts "Ну-с, что у нас тут..."
    
    system "WARNING: незначительное превышение тока статора, температуры обмоток." 
    system "INFO: Система охлаждения в норме." 
    main_character_thoughts "Превышение хоть и незначительное, но надолго оставлять генератор в таком состоянии нельзя."
    main_character_thoughts "Что бы сделать?.."
    
    "На панели имеется реостат управления током возбуждения."
    
    menu:
        "Нужно отключить часть нагрузочного оборудования":
            jump turn_off_some_of_load_equipment
        "Нужно повысить ток возбуждения":
            jump increase_exciting_current
        "Нужно понизить ток возбуждения":
            jump lower_exciting_current

label turn_off_some_of_load_equipment:
    main_character_thoughts "Придется дёрнуть Дмитрия Алексеевича, для того чтобы весь штаб потреблял меньше энергии." 
    main_character_thoughts "Но точно ли нет других приемлемых вариантов? Он, наверное, не будет рад такому решению."
    menu:
        "Связаться с Дмитрием Алексеевичем":
            jump reserve_generator_result_true

        "Повысить ток возбуждения":
            $ false_answer_count_for_character_reaction = false_answer_count_for_character_reaction + 1
            if false_answer_count_for_character_reaction >= 7:
                jump reserve_generator_result_choice
            else:
                jump increase_exciting_current

        "Понизить ток возбуждения":
            $ false_answer_count_for_character_reaction = false_answer_count_for_character_reaction + 1
            if false_answer_count_for_character_reaction >= 7:
                jump reserve_generator_result_choice
            else:
                jump lower_exciting_current

label reserve_generator_result_choice:
    main_character_thoughts "Пора уже решиться!"
    menu:
        "Связаться с Дмитрием Алексеевичем":
            jump reserve_generator_result_true
        "Повысить ток возбуждения":
            play sound potentiometer_rotation
            $ reserve_generator_result_false_increace_current = True
            jump reserve_generator_result_false
        "Понизить ток возбуждения":
            play sound potentiometer_rotation
            $ reserve_generator_result_false_lower_current = True
            jump reserve_generator_result_false

label increase_exciting_current:
    play sound potentiometer_rotation
    "Вы медленно повышаете сопротивление в цепи возбуждения генератора с помощью реостата. Температура и ток статора начинают увеличиваться."
    main_character_thoughts "По идее, через какое-то время температура должна упасть, так как идут переходные процессы. Или?.."
    menu:
        "Оставить реостат в текущем положении":
            $ reserve_generator_result_false_increace_current = True
            jump reserve_generator_result_false
        "Вернуть реостат в изначальное положение и отключить часть нагрузочного оборудования":
            $ false_answer_count_for_character_reaction = false_answer_count_for_character_reaction + 1
            if false_answer_count_for_character_reaction >= 7:
                play sound potentiometer_rotation
                jump reserve_generator_result_choice
            else:
                play sound potentiometer_rotation
                jump turn_off_some_of_load_equipment
        "Уменьшить ток возбуждения ниже изначального":
            $ false_answer_count_for_character_reaction = false_answer_count_for_character_reaction + 1
            if false_answer_count_for_character_reaction >= 7:
                play sound potentiometer_rotation
                jump reserve_generator_result_choice
            else:
                jump lower_exciting_current

label lower_exciting_current:
    play sound potentiometer_rotation
    "Вы медленно понижаете сопротивление в цепи возбуждения генератора с помощью реостата. Температура обмоток начинает медленно уменьшаться, а ток статора медленно увеличиваться."
    main_character_thoughts "По идее, когда переходные процессы закончатся, то ток в статоре стабилизируется. Или?.."
    menu:
        "Оставить реостат в текущем положении":
            $ reserve_generator_result_false_lower_current = True
            jump reserve_generator_result_false
        "Вернуть реостат в изначальное положение и отключить часть нагрузочного оборудования":
            $ false_answer_count_for_character_reaction = false_answer_count_for_character_reaction + 1
            if false_answer_count_for_character_reaction >= 7:
                play sound potentiometer_rotation
                jump reserve_generator_result_choice
            else:
                play sound potentiometer_rotation
                jump turn_off_some_of_load_equipment
        "Увеличить ток возбуждения выше изначального":
            $ false_answer_count_for_character_reaction = false_answer_count_for_character_reaction + 1
            if false_answer_count_for_character_reaction >= 7:
                play sound potentiometer_rotation
                jump reserve_generator_result_choice
            else:
                jump increase_exciting_current

label reserve_generator_result_false:
    main_character_thoughts "Да, всё так."

    main_character "Дмитрий Алексеевич, приём. Показания генератора были на пределе, но теперь ситуация постепенно стабилизируется."
    
    play sound walkie_talkie_1
    dmitriy_alekseevich "Отличная работа." 
    dmitriy_alekseevich "Если Вы с генератором всё, то идите в свой кабинет. Андрей Борисович хотел задать Вам несколько вопросов."
    
    main_character "Хорошо. Конец связи."
    
    jump corridor_after_reserve_generator

label reserve_generator_result_true:
    $ reserve_generator_result = True
    main_character "Дмитрий Алексеевич, приём. Генератор сейчас работает на пределе своих возможностей." 
    main_character "Температура обмотки и ток статора превышают номинальные значения." 
    main_character "Нужно временно отключить необязательное оборудование и воздержаться от включения нового, чтобы снизить нагрузку."
    
    play sound walkie_talkie_1
    dmitriy_alekseevich "Отключить? На какой объем мощности?"
        
    main_character "Если снизим мощность примерно на десять–пятнадцать процентов, параметры должны войти в норму."
    
    play sound walkie_talkie_1
    dmitriy_alekseevich "Ладно, это еще терпимо. Свяжусь с каждым отделом, скажу, чтобы они отключили у себя часть оборудования." 
    dmitriy_alekseevich "Суммарно десять процентов должно получиться." 
    dmitriy_alekseevich "Если Вы с генератором всё, то идите в свой кабинет. Андрей Борисович хотел задать Вам несколько вопросов."
    
    main_character "Хорошо. Конец связи."

    main_character_thoughts "Вроде, всё обошлось."

    stop music fadeout 1.0

    jump corridor_after_reserve_generator

label medcabinet:
    scene bg medical_ward at fullscreen_option_2 with fade
    main_character_thoughts "Ага. Медкабинет."

    if maks_damaged:
        $ patient_name = "Макс"
        $ patient_gender = "парень с очками"
        $ pronoun = "он"
        $ pronoun_obj = "ним"
        $ pronoun_obj_2 = "его"
        $ pronoun_obj_3 = "нему"
        $ patient_description = "должен быть парень с очками. Его должно быть задело взрывом."
        $ patient_description_2 = "он уже пришёл в сознание. Ему"
    else:
        $ patient_name = "Карина"
        $ patient_gender = "девушка с рыжими волосами"
        $ pronoun = "она"
        $ pronoun_obj = "ней"
        $ pronoun_obj_2 = "её"
        $ pronoun_obj_3 = "ней"
        $ patient_description = "должна быть девушка с рыжими волосами. Её должно быть задело взрывом."
        $ patient_description_2 = "она уже пришла в сознание. Ей"

    main_character_thoughts "[patient_name] где-то здесь."
    main_character_thoughts "Пациентов немного, я быстро найду [pronoun_obj_2]."
    nurse "Здравствуйте. Что Вам нужно?"
    main_character "Не подскажите, у вас тут [patient_description]"
    nurse "Да, [pronoun] лежит в кровати за занавеской."
    nurse "Мы [pronoun_obj_2] осмотрели, акустическая травма привела к потере сознания."
    nurse "Но не переживайте, [patient_description_2] следует только отлежаться и в течение суток избегать интенсивных движений."
    main_character_thoughts "Аллилуйя! С [pronoun_obj] всё в порядке."
    main_character "Могу я пройти к [pronoun_obj_3]?"
    nurse "Да, проходите."
    
    if maks_damaged:
        jump medcabinet_maks
    else:
        jump medcabinet_karina

label medcabinet_karina:
    scene bg karina_on_med_bed at fullscreen_option_2 with fade
    play music karina_theme

    main_character_thoughts "Спит. {w}Как будто просто уснула за рабочим столом — никакой бледности." 
    main_character_thoughts "Даже волосы, как всегда, аккуратно лежат." 
    main_character_thoughts "Если бы не больничная койка и тихий гул аппаратов, можно было бы подумать, что она просто отдыхает после работы."
    
    main_character_thoughts "Акустическая травма..." 
    main_character_thoughts "Значит, просто оглушило. От такой новости даже полегчало." 
    main_character_thoughts "Если она спит, то не надо будить. Ей явно не до моих угрызений совести." 
    
    main_character_thoughts "Если бы не моя ошибка... {w}Нет, сейчас не время разбирать «если бы». Карина жива — и это главное."
    
    main_character_thoughts "Что же, теперь пора действовать." 
    main_character_thoughts "Пока она восстанавливается, нужно проверить резервный генератор — вдруг саботажник добрался и до него." 
    main_character_thoughts "И разобраться наконец в той ошибке, из-за которой всё это произошло..."

    scene black with dissolve
    stop music fadeout 0.5
    
    jump reserve_generator

label medcabinet_maks:
    scene black with fade
    main_character_thoughts "Эх, Макс... Наверное, лежишь неподвижно, совсем бледный..."
    scene bg maks_on_med_bed at fullscreen_option_2 with quick_dissolve
    play music lullaby
    
    main_character_thoughts "А нет." 
    main_character_thoughts "Если бы не больничная койка, можно было подумать, что он просто задремал в лаборатории, уткнувшись в свои схемы." 
    main_character_thoughts "Даже веки подрагивают, будто он видит какой-то забавный сон."
    
    main_character_thoughts "Повезло... {w}Хотя нет, не повезло." 
    main_character_thoughts "Если бы тогда не мое решение, взрыва бы вообще не было."
    
    main_character_thoughts "Он же всегда выручал меня. Подсказывал, прикрывал, даже когда у меня возникали ошибки. А я..."
    
    main_character_thoughts "Нет. Самобичевание ему не поможет." 
    main_character_thoughts "Нужно действовать - проверить резервный генератор, найти саботажника, убедиться, что больше никто не пострадает."
    
    main_character_thoughts "Я всё исправлю."

    scene black with dissolve
    stop music fadeout 0.5
    
    jump reserve_generator

label corridor_after_reserve_generator:
    scene bg underground_corridor_2 at fullscreen_option_2 with fade

    main_character_thoughts "Ну вот, задача решена. Я молодец. Интересно, что за вопросы у Андрея Борисовича."
    
    if maks_damaged:
        main_character_thoughts "Не разузнали ли они про причину, по которой Макс оказался в медпункте..."
    elif karina_damaged:
        main_character_thoughts "Не разузнали ли они про причину, по которой Карина оказалась в медпункте..."
    
    play sound metal_door
    scene black
    pause 6.0
    play sound vitalization
    scene bg underground_dark_corridor_2 at fullscreen_option_2 with dissolve
    
    main_character_thoughts "Что такое?"
    
    main_character "Приём. Меня слышно?"
    
    play sound walkie_talkie_1
    dmitriy_alekseevich "Да. В чём дело?"
    
    main_character "Я всё ещё в коридорах под штабом. Но включилось аварийное освещение. Что произошло?"
    
    play sound walkie_talkie_1
    tatyana_gennadievna "Секунду. Я разберусь."
    
    tatyana_gennadievna "..."
    
    play sound walkie_talkie_1
    tatyana_gennadievna "Так, главное, сохраняйте спокойствие." 
    tatyana_gennadievna "Нижние этажи сейчас изолированы от верхних: двери заблокированы." 
    tatyana_gennadievna "Все каналы управления перерезаны: ни камеры, ни датчики, ни удалённый доступ не работают. Главный пульт слеп." 
    tatyana_gennadievna "Чтобы восстановить соединение, понадобится время."
    tatyana_gennadievna "Причина, скорее всего, в серверной. Потому что сеть перестает пинговаться дальше этого места."
    
    main_character "Я могу проверить."
    
    play sound walkie_talkie_1
    tatyana_gennadievna "Проверьте. Если удастся устранить неисправность, то процесс пойдет гораздо быстрее."
    
    play sound walkie_talkie_1
    dmitriy_alekseevich "Будьте осторожны. Если там с коммутаторами физически что-то произошло, то это означает, что Вы с саботажником находитесь одни в изолированном секторе." 
    dmitriy_alekseevich "Если заметите его, то не вступайте с ним в контакт, он может быть опасен. Я отправлю к выходам в нижние секторы охрану." 
    dmitriy_alekseevich "Когда Татьяна Геннадьевна восстановит соединение, часть из них будет охранять выходы, другая - патрулировать нижние коридоры." 
    dmitriy_alekseevich "Так мы точно поймаем вредителя, ему некуда будет бежать."
    
    main_character "Принято. Конец связи."

    scene black with dissolve
    
    jump server_room_after_blocking

label server_room_after_blocking:
    "Вы идете по тускло освещенным коридорам, пока не достигаете пункта своего назначения."

    scene bg server room with fade

    main_character "Приём, я в серверной." 
    main_character "Тут даже разбираться с причиной неполадки не нужно: из коммутатора выдернули все кабели и бросили на пол." 
    main_character "На нём остались вмятины. Проверять его работоспособность бессмысленно."
    
    play sound walkie_talkie_1
    tatyana_gennadievna "Посмотрите, на столе должен быть ещё один коммутатор."
    
    "Вы, действительно, замечаете на столе коммутатор, но видите, что он имеет только электрические интерфейсы, а разбившийся коммутатор - оптические." 
    "Каким образом можно обеспечить подключение к целому коммутатору? "
    
    menu:
        "Выполнить подключение невозможно":
            main_character "Да, на столе есть один, но у него интерфейсы электрические. Тут уже ничего не поделаешь."
            play sound walkie_talkie_1
            dmitriy_alekseevich "Да что Вы говорите? Мы же можем медиаконвертер установить!"
            main_character "Ну или так, да."
        "Требуется установка дополнительного устройства - медиаконвертера":
            main_character "Да, на столе есть один, но у него интерфейсы электрические. Тут есть где-нибудь медиаконвертер?"
        "Требуется найти переходные кабели с витой пары на оптику":
            main_character "Да, на столе есть один, но у него интерфейсы электрические." 
            main_character "Надо найти переходные кабели с витой пары на оптику."
            main_character "Ну, знаете, это как провод для зарядок USB на Type-C."
            play sound walkie_talkie_1
            dmitriy_alekseevich "Чего? Таких вообще не существует."
            dmitriy_alekseevich "Есть адаптер-переходник с витой пары на оптику. Медиаконвертер называется!"
            main_character "Ну да, адаптер. Это и имелось в виду."

    play sound walkie_talkie_1
    tatyana_gennadievna "Нет. {w}Медиаконвертера там нет."
    tatyana_gennadievna "Ладно, оставим эту затею. Мы со своей стороны всё решим."
    
    play sound walkie_talkie_hiss volume 0.35
    anton_alekseevich "Как слышно?.."
    stop sound fadeout 1
    
    main_character_thoughts "Что?"
    
    play sound walkie_talkie_hiss volume 0.35
    anton_alekseevich "Коллеги, меня слышно?.."
    stop sound fadeout 1
    
    main_character "Антон Алексеевич? Это Вы?!"
    
    play sound walkie_talkie_1
    play music anton_alekseevich_theme volume 0.35
    anton_alekseevich "Всем привет! Наконец, смог настроиться на ваш эфир."
    
    anton_alekseevich "У нас мало времени." 
    anton_alekseevich "Я всё разузнал, что происходит."
    
    anton_alekseevich "Наш саботажник, скорее всего, покинет здание через аварийный выход, так как этот выход заранее был разблокирован."
    
    anton_alekseevich "Он участник группировки по «Проекту Р.З.А.», его нужно срочно поймать, пока он не сбежал с нашими наработками..."
    play sound walkie_talkie_hiss volume 0.35
    anton_alekseevich "...Поймать любой ценой..."
    stop sound fadeout 1

    "Из-за помех Вы не можете разобрать слова."
    
    main_character "Антон Алексеевич? Вы пропадаете."
    
    play sound walkie_talkie_hiss
    anton_alekseevich "..."
    stop sound fadeout 1
    
    main_character "Приём!"

    stop music fadeout 1.0
    
    play sound walkie_talkie_1
    dmitriy_alekseevich "Да не отвечает он." 
    dmitriy_alekseevich "Видимо, связь пропала. Я выясню куда ведет этот аварийный выход, чтобы направить туда охрану." 
    dmitriy_alekseevich "Вам же лучше отправиться обратно к резервному генератору. Этот вредитель наверняка захочет его добить." 
    dmitriy_alekseevich "Как зайдете в помещение с панелью управления, то заприте за собой дверь. Так он не сможет добраться ни до Вас, ни до генератора." 
    dmitriy_alekseevich "Вперёд, не теряйте времени!"
    
    main_character "Хорошо, я иду."

    scene black with dissolve
    
    jump corridor_after_server_room

label corridor_after_server_room:
    scene bg underground_dark_corridor at fullscreen_option_2 with fade

    main_character_thoughts "Вот так неожиданность. Что же произошло с Антоном Алексеевичем?"
    
    main_character_thoughts "И этот «Проект Р.З.А.»..." 
    main_character_thoughts "Связан ли он с событиями на той подстанции?" 
    main_character_thoughts "Но как? {w}Чего они добиваются?"
    
    main_character_thoughts "Дым?"
    
    "Вы почувствовали резкий химический «аромат» плавящейся изоляции с кислотными нотками."
    
    main_character_thoughts "Что-то горит? Из... {w}Генераторного отдела! Он тут рядом!"
    
    main_character "Приём, из генераторного отдела идёт запах гари! Я иду туда."
    
    play sound walkie_talkie_1
    tatyana_gennadievna "Система пожаротушения не сработала?"
    
    main_character "Видимо, нет. Её придётся включить вручную." 
    main_character "Если огонь затронет генератор, то взрыв неминуем..."

    jump chase_saboteur_or_stop_the_fire

label chase_saboteur_or_stop_the_fire:
    play sound step_on_metal_1
    pause 0.3
    play sound step_on_metal_2
    pause 0.3
    play sound step_on_metal_1
    scene bg corridor_saboteur at fullscreen_option_2
    
    main_character "А?.. {w}Это... {w}Он?"

    image corridor_saboteur_run:
        "act I/backgrounds/bg corridor_saboteur_run.webp"
        zoom 5.0
        xanchor 0.6
        yanchor 0.3
        xpos 0.0
        ypos 0.0
        linear 1.0 zoom 1.15 xanchor 0.0 yanchor 0.0

    scene corridor_saboteur_run
    play sound step_on_metal_1
    pause 0.2
    play sound step_on_metal_2
    pause 0.2
    play sound step_on_metal_1
    pause 0.2
    play sound step_on_metal_2
    pause 0.2
    play sound step_on_metal_1
    pause 0.2
    play sound step_on_metal_2
    pause 0.2
    play sound step_on_metal_1
    pause 0.2
    play sound step_on_metal_2
    pause 0.2
    play sound step_on_metal_1
    
    main_character "Стой!"

    call screen timed_menu([    
        {"caption": "Преследовать", "value": "chase"},
        {"caption": "Остановить пожар", "value": "stop_the_fire"}
    ], duration=2.5)
    
    if _return == "chase" or _return == "auto_choice":
        scene black with quick_dissolve
        "Вы продолжаете преследовать человека в оранжевом комбинезоне через бесконечные коридоры."
        "Но чувствуете, что из-за угарного газа, который сильно распространился по помещениям, Вам становится трудно дышать." 
        "Вы начинаете терять сознание. Его, как Вы полагаете, саботажника, не догнать." 
        "Кроме Вас больше некому остановить пожар."
        play sound walkie_talkie_1
        sofonov "Приём. Вы долго не отвечаете." 
        sofonov "Если Вы меня слышите, то знайте, что мы начинаем эвакуацию персонала." 
        sofonov "Мы не знаем где Вы сейчас находитесь." 
        sofonov "Прошу заранее простить, но после эвакуации основного персонала у нас не хватит времени, чтобы добраться до нижних этажей штаба и найти Вас."
        sofonov "Поэтому, если Вы не откликнитесь, для Вас наступит... {w}конец."
        jump chase_saboteur_or_stop_the_fire
    elif _return == "stop_the_fire":
        scene black with quick_dissolve
        "Человек в оранжевом комбинезоне скрывается в тёмном далеке коридора."
        scene bg underground_dark_corridor at fullscreen_option_2 with quick_dissolve

        main_character "Он был прямо передо мной. Прямо передо мной!"
        
        play sound walkie_talkie_1
        tatyana_gennadievna "Кто?"
        
        main_character "Саботажник! Но он убежал." 
        main_character "Он был в противопожарном оранжевом комбинезоне и в противогазе. Лица не было видно." 
        main_character "Мне нужно срочно остановить пожар. Дым постепенно усиливается. Где-то рядом есть противогаз?"
        
        play sound walkie_talkie_1
        dmitriy_alekseevich "На складе должны были остаться старые комплекты."
        
        main_character "Отлично. Иду туда."
        
        main_character_thoughts "Видимо, саботажник всё это и устроил. Он же как раз был в комбинезоне для защиты от огня."

        jump warehouse

label warehouse:
    scene black with quick_dissolve
    "После некоторого времени вы оказываетесь на месте. Вы стараетесь сдерживать дыхание, чтобы меньше вдыхать угарного газа."

    scene bg warehouse at fullscreen_option_2 with fade

    main_character_thoughts "Я на месте."
    
    main_character_thoughts "Так, дверь с электронным замком."
    
    main_character "Я у склада. Мне нужен пароль, чтобы войти. Приём."
    
    play sound walkie_talkie_1
    dmitriy_alekseevich "Сейчас найду. Момент."
    
    dmitriy_alekseevich "..."

    if reserve_generator_result:
        dmitriy_alekseevich "1108"
        "Вы вводите цифры на панели." 
        "Дверь открыта."
        play sound open_steel_door_2
        jump warehouse_wardrobe
    else:
        scene black
        play sound power_off

        main_character "Что случилось? Погас свет. Я ничего не вижу."
        
        play sound walkie_talkie_1
        dmitriy_alekseevich "У нас тоже."
        
        main_character "Но это же значит, что..."
        
        play sound walkie_talkie_1
        dmitriy_alekseevich "Вы же разобрались с генератором!"
        
        if reserve_generator_result_false_increace_current:
            main_character "Да, пришлось повысить ток возбуждения, чтобы устаканить температуру обмоток."
            play sound walkie_talkie_1
            dmitriy_alekseevich "Какой повысить!? Это еще больше нагреет обмотки!" 
            dmitriy_alekseevich "Вот защита от перегрузки и сработала! Как теперь остановить пожар!? Всё обесточено!"
        else:
            main_character "Да, пришлось понизить ток возбуждения, чтобы устаканить температуру обмоток."
            play sound walkie_talkie_1
            dmitriy_alekseevich "Какой понизить!? Из-за этого могут возникнуть просадки напряжения!"
            dmitriy_alekseevich "А мы еще включили установки для наших опытов! Вот защита от перегрузки и сработала!" 
            dmitriy_alekseevich "Как теперь остановить пожар!? Всё обесточено!"
        
        "Вы чувствуете как дым становится всё плотнее."
        main_character "Кхе-кхе..." 
        main_character_thoughts "Так, сейчас. {w}Сейчас." 
        main_character "Подсвечу себе путь телефоном и так дойду до генераторного отдела!"
        
        "Вы суетливо пытаетесь достать из кармана свой телефон."
        
        play sound item_falling_to_floor
        "Но из-за дрожжания Ваших рук телефон падает на пол."
        
        main_character "Чёрт! Он выпал! Не могу его найти!" 
        main_character "Кхе-кхе... Дыма становиться всё больше..."
        
        play sound walkie_talkie_1
        sofonov "Начинайте эвакуацию персонала. {w}Это конец."

        pause 5.0

        jump reserve_generator

label warehouse_wardrobe:
    scene bg warehouse_wardrobe with quick_dissolve

    main_character "Я внутри. Где должны быть эти комплекты?"
    
    play sound walkie_talkie_1
    dmitriy_alekseevich "В одном из шкафов. Надо поискать."
    
    main_character_thoughts "Поискать... Ну ладно, начнём с этого."
    
    play sound open_door
    scene bg warehouse_opened_wardrobe with quick_dissolve
    
    main_character_thoughts "Бинго."
    
    main_character "Есть. Начинаю надевать. Затем отправлюсь в генераторный отдел."
    
    play sound walkie_talkie_1
    dmitriy_alekseevich "Принято."

    scene black with dissolve

    play sound put_on_clothes
    "Тягучий дым медленно проникает в помещение. Вы торопливо надеваете противопожарный комбинезон — плотный и тяжелый." 
    "Каждый его складка обволакивает тело, стесняя движения, прибавляя тяжесть и жар, словно сковывая свободу дыхания заранее."
    "Противогаз надевается туго, и дыхание здесь становится усилием — каждый вдох словно пробирается сквозь непробиваемую преграду, заставляя грудь сжиматься."
    "Глаза напрягаются, пытаясь привыкнуть к искаженному миру за стеклами маски — все вокруг кажется размытым и чужим."

    scene bg warehouse_empty_wardrobe with quick_dissolve
    
    main_character_thoughts "Фух-х, как же в нём душно. Рацию придется держать в руке - карманов у комбинезона нет." 
    main_character_thoughts "Да и говорить по рации уже не получится - из-за противогаза мою речь не будет слышно."
    main_character_thoughts "Ну что же, вперед."

    scene black with quick_dissolve
    
    jump main_generator_panel

label main_generator_panel:
    "Шаг за шагом Вы погружаетесь в гущи тёмных коридоров." 
    "Тяжёлый комбинезон цепляется за тело, стесняя движения, заставляя мышцы сдаваться под грузом неудобства и жары."
    "Путь впереди словно бесконечен — тёмные стены сливаются в одноцветный фон, лишь тусклый свет аварийных ламп подчеркивают тяжесть совершённых шагов."

    main_character_thoughts "Чем дальше я иду, тем жарче становится. Смогу ли я долго продержаться в этом костюме?"

    "Несмотря на усталость и тяжесть одежды, впереди виднеется генераторный зал."
    
    main_character_thoughts "Почти на месте..."
    play sound open_steel_door_2
    scene bg generation_panel with dissolve
    
    main_character_thoughts "Кошмар... {w}Надо дойти до пульта управления..."

    scene bg generation_panel_blur with dissolve

    play music deafening_in_ears

    main_character_thoughts "Голова кружится..."

    "Из-за духоты и тесноты комбинезона Вас с каждой секундой всё сильнее преследует ощущение нехватки кислорода."
    
    play sound walkie_talkie_1
    dmitriy_alekseevich "Прием. Ну что у Вас там?"
    
    main_character_thoughts "Я почти у цели, но этот шум в ушах..."
    
    main_character_thoughts "Надо лишь собраться с мыслями."
    
    play sound walkie_talkie_1
    dmitriy_alekseevich "Ответьте!"
    
    main_character_thoughts "Как же все так обернулось?"
    
    main_character_thoughts "Ведь ничего такого не предвещалось..."
    stop music fadeout 1
    play sound inhale
    scene bg generation_panel with dissolve
    
    main_character_thoughts "Хватит ныть. {w}Я смогу." 

    jump main_generator_panel_task
    
label main_generator_panel_task:
    scene bg generation_panel_close at fullscreen_option_2 with fade

    play sound walkie_talkie_1
    sofonov "Если Вы нас слышите, то знайте, что сейчас всё в ваших руках." 
    sofonov "Желаю удачи." 
    sofonov "Мы надеемся на Вас."
    
    main_character_thoughts "Где оно?.."
    
    main_character_thoughts "Вот кнопка."
    
    play sound keyboard_once_type
    main_character_thoughts "..."
    play sound keyboard_once_type
    pause 0.2
    play sound keyboard_once_type
    pause 0.2
    play sound keyboard_once_type
    pause 0.2
    play sound keyboard_once_type
    
    main_character_thoughts "Давай, ну же!"

    "На экране возникло следующее сообщение."

    screen final_task_for_act_I_at_left():
        frame:
            background "#000000"  # Цвет заливки
            xpadding 20
            ypadding 0
            xalign 0.05
            yalign 0.1
            has vbox
            text '''
=== АВАРИЙНЫЙ ПРОТОКОЛ РЕАКТОРА R-2024 ===
    Доступные функции:
    1. mix_chemicals(ratio)     - соотношение A/B (1-4)
    2. enable_pump(power)       - мощность % (0-100)
    3. start_cooling(time)      - длительность сек (10-60)
    
    Текущий статус:
    - Давление: 4.2 MPa (КРИТИЧЕСКОЕ)
    - Температура: 680°C
    - Хладагент: 12% 
    
    Введите команды для активации аварийного охлаждения:''' xpos 0 ypos 0 font "fonts/couriernew.ttf" size 28 color "#c96464"
    
    screen final_task_for_act_I_center():
        frame:
            background "#000000"  # Цвет заливки
            xpadding 20
            ypadding 0
            xalign 0.50
            yalign 0.1
            has vbox
            text '''
=== АВАРИЙНЫЙ ПРОТОКОЛ РЕАКТОРА R-2024 ===
    Доступные функции:
    1. mix_chemicals(ratio)     - соотношение A/B (1-4)
    2. enable_pump(power)       - мощность % (0-100)
    3. start_cooling(time)      - длительность сек (10-60)
    
    Текущий статус:
    - Давление: 4.2 MPa (КРИТИЧЕСКОЕ)
    - Температура: 680°C
    - Хладагент: 12% 
    
    Введите команды для активации аварийного охлаждения:''' xpos 0 ypos 0 font "fonts/couriernew.ttf" size 28 color "#c96464"
        
    show screen final_task_for_act_I_center
    pause 2.0
    main_character_thoughts "Прекрасно. Чтобы запустить вручную систему пожаротушения, нужно ввести команды... Ну, попробуем."
    hide screen final_task_for_act_I_center
    show screen final_task_for_act_I_at_left

    play music main_theme_heavy_metal

    $ commands = []

    $ time_expired = False
    show screen timer(200, False)
    label input_loop:
        hide screen command_input_screen
        if time_expired:
            hide screen command_input_screen
            hide screen timer 
            hide screen final_task_for_act_I_at_left
            stop music fadeout 1.0
            "Время вышло."
            jump bad_ending
        if len(commands) == 3:
            $ check_sequence_error = check_sequence(commands)
            if check_sequence_error and not time_expired:
                "[check_sequence_error]"
                $ commands = []
                "Введите доступные функции."
                main_character_thoughts "Нужно по очереди в нужной последовательности ввести названия доступных команд с правильными числами в скобках каждой функции..."
                jump input_loop
            else:
                stop music fadeout 1.0
                hide screen timer
                hide screen final_task_for_act_I_at_left with dissolve
                play sound vitalization
                pause 2.0
                play sound sprinkler
                pause 3.0
                scene black with slowly_dissolve
                stop sound fadeout 1.0
                jump good_ending

        if time_expired:
            hide screen command_input_screen
            hide screen timer 
            hide screen final_task_for_act_I_at_left
            "Время вышло."
            jump bad_ending
        else:
            $ user_input  = ""
            call screen command_input_screen
            $ validate_command_error = validate_command(user_input.strip())

            if validate_command_error:
                "[validate_command_error]"
                main_character_thoughts "Нужно по очереди в нужной последовательности ввести названия доступных команд с правильными числами в скобках каждой функции..."
                $ commands = []
            else:
                $ validate_command_diapasons_error = check_diapasons(user_input.strip())
                if validate_command_diapasons_error:
                    "[validate_command_diapasons_error]"
                    main_character_thoughts "В последней введенной мною функции нужно ввести другое значение..."
                    $ commands = []
                else:
                    $ commands.append(user_input)

            jump input_loop

label bad_ending:
    scene black with dissolve
    "Вы не успеваете запустить систему пожаротушения. Огонь перекидывается на реактор. Взрыв неминуем."
    
    play sound walkie_talkie_1
    sofonov "Приём. От Вас нет никаких вестей. Мы начинаем эвакуацию персонала." 
    sofonov "Если Вы еще нас слышите, то знайте, что для Вас... {w}это конец."

    scene black
    pause(1.0)
    
    jump main_generator_panel_task

label good_ending:
    hide screen final_task_for_act_I
    scene bg ending_act_1 at fullscreen_option_2 with fade

    window hide

    play music main_theme_short fadein 1.0

    pause 1.0

    $ nvl_custom_bg = None

    nvl clear
    nvl_text '''
Получилось. Пожар потушен, никто не пострадает. Но вопросы остались.

Антон Алексеевич жив — его голос в рации подтвердил это. Но где он? 

Почему скрывается?

Кто скрывался под тем оранжевым комбинезоном в коридоре? 

Он явно профессионал, слишком хорошо знает штаб. Как он обошёл защиту?

У него есть доступ к ядру сети. Или свой человек в IT. Неужели кто из наших мог это сделать?'''

    nvl clear

    nvl_text '''
«Проект Р.З.А.»... Видимо, они платили Макару, знали наши системы. Этот саботажник помогает им. 

Всё это — лишь начало. Они не остановятся. Следующая атака будет хуже.
     
Надо найти Антона Алексеевича. Разобраться с людьми из этого проекта.
     
Хоть мы предотвратили катастрофу, но война ещё не окончена.'''

    nvl hide

    $ nvl_custom_bg = "gui/nvl.png"

    image end_of_act_1_video = Movie(play="video/end_of_act_1.webm", loop=False)
    show end_of_act_1_video at fullscreen with dissolve
    $ renpy.pause(5.0, hard=True)
    stop music fadeout 0.5
    $ renpy.pause(3.0, hard=True)
    scene black
    $ renpy.pause(3.0, hard=True)

    $ renpy.full_restart()

