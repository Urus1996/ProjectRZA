label start:
    stop music fadeout 1
    "Все персонажи и события являются вымышленными, и любое совпадение с реально живущими или жившими людьми случайно."
    "Любые отсылки к реальным людям непреднамеренны и являются продуктом творческого воображения."
    
    jump control_panel_down

label control_panel_down:
    scene bg generation_panel_blur with fade

    play music deafening_in_ears

    main_character_thoughts "Голова кружится..."
    
    play sound walkie_talkie_1

    walkie_talkie "Приём. Ну что у Вас там?"
    
    main_character_thoughts "Я почти у цели, но этот шум в ушах..."
    
    main_character_thoughts "Надо лишь собраться с мыслями."

    play sound walkie_talkie_1
    
    walkie_talkie "Ответьте!"
    
    main_character_thoughts "Как же все так обернулось?"
    
    main_character_thoughts "Ведь ничего такого не предвещалось..."

    stop music fadeout 1
    
    scene black with dissolve
    
    jump home

label home:
    "Утро того же дня..." 
    
    "Ваш сон прерывает телефонный звонок."

    play sound phone_vibration
    
    scene bg home_calling_phone at fullscreen with quick_dissolve

    "С сильной неохотой и огромным усилием Вы открываете глаза."
    
    main_character_thoughts "6:30? Кому взбрело в голову звонить в такое время?"

    play sound phone_vibration
    
    "Сонной рукой Вы дотягиваетесь до телефона."
    
    main_character_thoughts "Антон Алексеевич? Неожиданно."

    scene bg home_without_phone at fullscreen with quick_dissolve

    play sound take_1
    
    main_character "Слушаю."
    
    anton_alekseevich "Алло, привет! Прости, мне очень неловко, что так рано тебе звоню, но у нас возникла непростая ситуация."
    
    anton_alekseevich "В штабе отключился наш основной генератор, и пока мы подключили резервный."
    
    anton_alekseevich "В любой другой день я бы не стал тебя вот так беспокоить, но сегодня у нас несколько отделов проводят опыты, с которыми резервный генератор не справится по мощности."
    
    anton_alekseevich "Можешь, пожалуйста, посмотреть, что там случилось? Иначе день работы всего штаба уйдет впустую. {w} Это срочно, и такая задача по силам только тебе."
    
    "Еще не отойдя от своих сладких снов, вы отвечаете машинально."
    
    main_character "Привет. {w} Да, посмотрю..."
    
    anton_alekseevich "Супер! {w} Встретимся у меня в кабинете, я дам вводные."
    
    main_character "Да, хорошо..."
    
    anton_alekseevich "Хорошо, спасибо! Давай."

    main_character "Давай..."

    play sound take_1

    scene bg home_phone at fullscreen with quick_dissolve 

    ""
    
    "После пары мгновений, глядя в потолок, Вы окончательно просыпаетесь."
    
    main_character_thoughts "Так стоп... {w} Что?"
    
    main_character_thoughts "Как мог отключиться основной генератор?"
    
    main_character_thoughts "М-м-м, наверное, это связано с новым обновлением программного обеспечения в системе автоматики, которое было внедрено позавчера."
    
    main_character_thoughts "Ладно, стоит поторопиться. {w} За выезд в такую рань мне полагается дополнительный выходной, я считаю."
    
    jump street_nti

label street_nti:
    scene bg city_nti at fullscreen with fade

    play music track_1

    main_character_thoughts "Наш штаб корпорации НТИ - величественный небоскреб, который возвышается над городским пейзажем, его стеклянные фасады отражают солнечные лучи."

    main_character_thoughts "Этот штаб — не просто офисное здание, а настоящий технологический комплекс, систему которого я помогаю поддерживать и совершенствовать."
    
    main_character_thoughts "Однако за привычными офисами верхних этажей скрывается гораздо больше."

    scene bg undergroung_nti:
        zoom 1.3
        xalign 1
        yalign 1
    with dissolve 
    
    main_character_thoughts "Уходя глубоко под землю, комплекс открывает свои тайны: именно здесь, в подземных лабораториях и исследовательских отделах, инженеры и ученые работают над созданием инновационных технологий будущего."

    main_character_thoughts "Величайшие умы собрались здесь. {w}В одном месте. {w}В нашей корпорации."
    main_character_thoughts "В наше время, если не хочешь, чтобы тебя обогнали конкуренты, тебе нужно иметь много ресурсов и залечь на дно со своими идеями."
    main_character_thoughts "В буквальном смысле. Утечка информации о наших разработках может дорого обойтись. Особенно, если они попадут в не те руки."
    
    scene bg main_generator at fullscreen with dissolve 

    main_character_thoughts "В самом сердце здания, на самых нижних уровнях, находится мощный генератор, который обеспечивает электроэнергией весь комплекс."
    
    main_character_thoughts "Этот скрытый источник питания позволяет корпорации функционировать независимо от городских сетей, гарантируя бесперебойную работу."
    
    scene bg nti_build at fullscreen with dissolve 

    main_character_thoughts "Итак, я почти на месте. Прежде чем пройти в кабинет шефа, меня, как и всех, встретит Карина - его заместитель."
    
    jump deputy_office

label deputy_office:
    stop music fadeout 0.5
    pause 0.5
    play music karina_theme

    scene bg karina_room at fullscreen with fade

    show karina norm at resize_character with quick_dissolve

    karina "Доброе утро! Антон Алексеевич на совещании, освободится через пару минут. Можешь пока присесть."
    
    main_character_thoughts "Карина уже на месте. Видимо, шеф тоже сообщил ей об этом происшествии." 
    main_character_thoughts "Если произошло действительно что-то серьезное, то она координирует работу штаба. Правая рука нашего шефа, как-никак."
    
    main_character_thoughts "Она умело управляет оформлением документов и отчетов, что способствует прозрачности и эффективности работы организации."
    
    main_character_thoughts "Своей общительностью она умеет находить общий язык с различными отделами и коллегами, создавая атмосферу взаимопонимания и сотрудничества."

    main_character "Ты ведь уже в курсе, почему сегодня мы ранние пташки?"
    
    karina "Да. Это же надо отказать генератору именно сегодня, когда уже все подготовили для испытаний."

    show karina unhappy at resize_character with quick_dissolve
    
    karina "А сроки и так поджимают, это не может не тревожить меня. Все отделы корпорации работают на износ, стараясь выполнить свои задачи как можно быстрее."
    
    karina "Я вижу, как это сказывается на них - усталость, стресс, нервозность. Это беспокоит меня, ведь я понимаю, что такой темп не может продолжаться долго без последствий."

    karina "Мои опасения вызывает и то, что в такой спешке высока вероятность ошибок в расчетах и проектировании."
    
    karina "Мы не можем позволить себе допустить ни единой ошибки - это может поставить под угрозу весь проект." 
    karina "Но когда люди работают на пределе своих сил, внимательность и аккуратность неизбежно страдают."
    
    karina "Я обязательно подниму этот вопрос на ближайшем совещании с Антоном Алексеевичем."

    show karina norm at resize_character with quick_dissolve

    karina "Кстати, раз уж ты здесь, можешь помочь мне с одним вопросом? Отдел разработки автоматического управления прислал нам отчет на согласование."
    
    karina "Я просмотрела его, и мне показалось, что в одном месте они могли допустить ошибку. Но я не уверена на сто процентов."
    
    karina "Можешь пробежаться глазами по отчету, пока Антон Алексеевич не освободится?"
    
    karina "Я буду очень признательна за твою помощь!"
    
    main_character "Ну давай. Делать пока всё равно нечего."

    play sound take_1

    hide karina with quick_dissolve

    "Взяв в руки отчет с парой сотен страниц, Вы, не особо вчитываясь в текст четырнадцатого шрифта, пролистываете страницу за страницей с серьезным видом, {w}пока не натыкаетесь на первый визуально простой рисунок."

    show karina_task_1:
        xpos 425
        ypos 100
        zoom 1

    main_character_thoughts "Может, хотя бы рисунок проверю. Отчёт всё равно был на проверке у нескольких людей, наверное."

    jump karina_task_1_menu

label karina_task_1_menu:
    show karina_task_1:
        xpos 600
        ypos 100
        zoom 0.7

    $ special_case = False

    menu:
        "Слушай, Карина, в целом, здесь всё правильно.":

            $ false_answer_count_for_character_reaction = false_answer_count_for_character_reaction + 1

            jump karina_task_1_false

        "Карина, тут на рисунке ошибка: эквивалентное звено должно быть равно \"(5p² + p + 1)/p\"":

            $ false_answer_count_for_character_reaction = 0

            jump karina_task_1_true

        "Карина, тут на рисунке ошибка: эквивалентное звено должно быть равно \"1/p + 5\"":

            $ false_answer_count_for_character_reaction = false_answer_count_for_character_reaction + 1

            jump karina_task_1_false
    
label karina_task_1_false:

    hide karina_task_1

    main_character "Хотя... Подожди. Я еще подумаю."

    if false_answer_count_for_character_reaction >= 3:
        show karina norm at resize_character with quick_dissolve

        karina "Ха-ха-ха! {w}Ты прикалываешься? {w}Столько раздумий из-за одной картинки?"
        $ false_answer_count_for_character_reaction = 0
        hide karina with quick_dissolve

    main_character_thoughts "Насколько я помню, при параллельном соединении звеньев передаточные функции складываются, а при последовательном - умножаются."

    jump karina_task_1_menu

label karina_task_1_true:

    hide karina_task_1

    show karina norm at resize_character with quick_dissolve

    karina "Да, точно! Так и думала, что тут что-то не так. {w}Отправлю им на доработку..."
    
    play sound selector

    "Внезапно доносятся звуки из интеркома."
    
    show karina look at resize_character with quick_dissolve

    anton_alekseevich "Карина, я уже освободился. Если кто придет ко мне, то запускай."

    show karina norm at resize_character with quick_dissolve
    
    karina "Ну, мы всё услышали. Давай, удачи. {w}Спасибо за помощь!"

    stop music fadeout 1

    play sound door_opening

    play sound door_closing
    
    jump director_office