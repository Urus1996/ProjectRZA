label director_office:
    scene bg nti_director_room at fullscreen with fade

    play music anton_alekseevich_theme

    show anton_alekseevich happy at resize_character with quick_dissolve 

    anton_alekseevich "А вот и ты! Присаживайся."
    
    main_character_thoughts "Антон Алексеевич - это вдохновляющая личность, чья энергия и страсть к инновациям не знают границ. Своим примером он вдохновляет свою команду на большие свершения и поощряет к творческому мышлению."
    
    main_character_thoughts "Его личные качества включают в себя неутомимую работоспособность, стремление к самосовершенствованию и способность видеть возможности там, где другие видят препятствия."

    main_character_thoughts "В общем, он неотъемлемая часть развития нашей корпорации."

    main_character "Привет. Надеюсь, всё дело в слабо затянутых контактах в системе автоматики или в скриптах программного обеспечения."
    
    main_character "Потому что пока у меня нет идей, из-за чего это могло произойти."

    anton_alekseevich "Вот сейчас я покажу отчет смотровой бригады, а ты мне скажешь в чем точно дело."
    
    anton_alekseevich "Пару часов назад в генераторном отделе сработали терминалы релейной защиты."

    anton_alekseevich "Возможно, это действительно связано со вчерашним обновлением ПО."

    anton_alekseevich "Оно хоть и не затрагивает напрямую терминалы, но всё же это событие меня тревожит. Генератор несколько лет работает исправно, и терминалы ничего не фиксировали за всё это время."

    anton_alekseevich "Вот взгляни."

    show anton_alekseevich_task_1:
        xpos 60
        ypos 40
        zoom 1.7

    anton_alekseevich "Наладчики прислали участок схемы нашей сети и указали выключатели, которые получили сигналы отключения от терминала. Что скажешь?"

    hide anton_alekseevich with quick_dissolve

    jump anton_alekseevich_task_1_menu

label anton_alekseevich_task_1_menu:
    $ special_case = True

    show anton_alekseevich_task_1:
        xpos 60
        ypos 130
        zoom 1.7

    menu:
        "Q2 не отключился. Либо сработал УРОВ выключателя Q2, что предполагает повреждение в генераторе, либо сработала защита двухобмоточного трансформатора, но выключатель Q2 оказался неисправным.":
            
            $ false_answer_count_for_character_reaction = 0
            $ special_case = False

            jump anton_alekseevich_task_1_true

        "Q2 не отключился. Значит, с генератором все в порядке. Отключились только выключатели, которые примыкают к трансформаторам. Поэтому повреждение произошло только в них одновременно.":
            
            $ false_answer_count_for_character_reaction = false_answer_count_for_character_reaction + 1

            main_character_thoughts "Хотя... Одновременное возникновение КЗ на двух элементах очень маловероятно." 

            jump anton_alekseevich_task_1_false

        "Весь блок изолирован от остальной сети. По методическим указаниям по расчету защит блока генератор-трансформатор это выполняется для того, чтобы при КЗ в генераторе в него не поступали токи подпитки от двигателей со стороны собственных нужд и со стороны ВН двухобмоточного трансформатора.":
            
            $ false_answer_count_for_character_reaction = false_answer_count_for_character_reaction + 1

            main_character_thoughts "Хотя... В указаниях вряд ли такое пишут. Если КЗ в генераторе, то должен отключаться только генераторный выключатель, то есть Q2." 

            jump anton_alekseevich_task_1_false

label anton_alekseevich_task_1_false:
    main_character_thoughts "Если вспомнить, то..." 

    main_character_thoughts "При неисправности в генераторе должен отключаться только генераторный выключатель." 

    main_character_thoughts "Если этот выключатель неисправен, то должен быть изолирован весь блок, то есть должны отключиться все трансформаторные выключатели."

    if false_answer_count_for_character_reaction >= 3:
        hide anton_alekseevich_task_1
        show anton_alekseevich happy at resize_character with quick_dissolve
        anton_alekseevich "Думай, конечно, сколько угодно. И пусть весь мир тебя подождет."
        $ false_answer_count_for_character_reaction = 0
        hide anton_alekseevich with quick_dissolve
        show anton_alekseevich_task_1:
            xpos 60
            ypos 40
            zoom 1.7
            
    jump anton_alekseevich_task_1_menu

label anton_alekseevich_task_1_true:
    hide anton_alekseevich_task_1
    show anton_alekseevich happy at resize_character with quick_dissolve

    anton_alekseevich "Что же, раз неисправность может быть не в генераторе, то от этого в какой-то степени легче. И последний вопрос, ответ на который хотелось бы от тебя услышать."
    show anton_alekseevich_task_2:
            xpos 60
            ypos 40
            zoom 1
    anton_alekseevich "При повреждении в каком месте сработали бы защиты генератора?" 
    anton_alekseevich "Дело в том, что я пару минут назад созванивался с ремонтным отделом."
    anton_alekseevich "Они убедили меня в том, что вскрывать корпус и проводить осмотр каждой секции генератора будет очень затратно по времени."
    anton_alekseevich "Сейчас разбрасываться временем - роскошь для нас. Если мы узнаем приблизительные места повреждений хотя бы в теории, то сможем уже сейчас прикинуть пути дальнейших действий по восстановлению основного питания."

    jump anton_alekseevich_task_2_menu

label anton_alekseevich_task_2_menu:
    $ special_case = False
    hide anton_alekseevich with quick_dissolve
    hide anton_alekseevich_task_2
    show anton_alekseevich_task_2_option_1:
            xpos 400
            ypos 5
            zoom 0.8
    show anton_alekseevich_task_2_option_2:
            xpos 860
            ypos 5
            zoom 0.8
    show anton_alekseevich_task_2_option_3:
            xpos 1400
            ypos 5
            zoom 0.8

    menu:
        "Вариант 1: Все защиты способны сработать при КЗ как в самом генераторе, так и на смежных участках.":
            $ false_answer_count_for_character_reaction = false_answer_count_for_character_reaction + 1

            main_character "Потому что защиты генератора всегда выполняются с относительной селективностью."

            jump anton_alekseevich_task_2_false

        "Вариант 2: Все защиты способны сработать только при КЗ в местах установки измерительных трансформаторов тока":
            $ false_answer_count_for_character_reaction = false_answer_count_for_character_reaction + 1

            main_character "Это согласно текущим ГОСТам. Генераторы должны иметь только защиты с абсолютной селективностью." 
            main_character "А это значит, что защиты среагируют на повреждения только на выводах генератора и в его нейтрали." 

            jump anton_alekseevich_task_2_false

        "Вариант 3: Защиты с абсолютной селективностью сработают только в пределах установки измерительных трансформаторов тока, а с относительной - и на смежных участках.":
            $ false_answer_count_for_character_reaction = 0

            hide anton_alekseevich_task_2_option_1
            hide anton_alekseevich_task_2_option_2
            hide anton_alekseevich_task_2_option_3

            main_character "Это если мы говорим только о генераторе. Он ведь оснащен защитами с абсолютной и относительной селективностью."

            jump anton_alekseevich_task_2_true    

label anton_alekseevich_task_2_false:
    main_character_thoughts "Хотя, вообще..." 

    main_character "Подожди. Я ещё подумаю." 

    if false_answer_count_for_character_reaction >= 2:
        hide anton_alekseevich_task_2_option_1
        hide anton_alekseevich_task_2_option_2
        hide anton_alekseevich_task_2_option_3
        show anton_alekseevich happy at resize_character with quick_dissolve
        anton_alekseevich "Слушай, а как давно у тебя были курсы повышения квалификации?"
        $ false_answer_count_for_character_reaction = 0
        hide anton_alekseevich with quick_dissolve

    main_character_thoughts "Генератор же оснащается защитами с абсолютной и относительной селективностью." 

    main_character_thoughts "Защиты с абсолютной селективностью реагируют на повреждения в обмотках статора и ротора, а также на выводах генератора." 

    main_character_thoughts "Защиты с относительной селективностью реагируют на повреждения на выводах генератора, а также на повреждения в смежных участках, в нашем случае на силовых трансформаторах." 
            
    jump anton_alekseevich_task_2_menu

label anton_alekseevich_task_2_true:
    
    show anton_alekseevich serious at resize_character with quick_dissolve
    anton_alekseevich "Хм-м-м, то же самое сказал Макс..."
    show anton_alekseevich happy at resize_character with quick_dissolve
    anton_alekseevich "Это он сообщил мне о срабатывании защит. Думаю, тебе стоит с ним поговорить об этом и разобраться из-за чего это произошло."
    anton_alekseevich "Он сейчас у себя на полигоне. Спасибо за консультацию. Надеюсь, вы выявите причину неполадки." 
    anton_alekseevich "Я пока распоряжусь, чтобы отдел исследований ограничил потребление электричества еще на какое-то время, и сообщу ремонтному отделу о твоих предположениях."
    
    anton_alekseevich "А, еще кое-что." 
    anton_alekseevich "Этой ночью были зафиксированы скачки напряжения в нескольких отделах. Не знаешь с чем это может быть связано?"
    
    hide anton_alekseevich with quick_dissolve

    $ special_case = True
    menu:
        "Наверное, повреждение системы РПН одного из трансформаторов. Нам с ремонтного отдела уже неделю твердят о том, что с отпайками что-то не то. Но у них по плану этот трансформатор только завтра в ремонт пойдет.":
            $ voltage_skachki_true = True
            show anton_alekseevich happy at resize_character with quick_dissolve
            anton_alekseevich "А-а-а, понял. Тогда позвоню им, потороплю с ремонтом. Нам эти скачки во время испытаний не хотелось бы наблюдать."
            
        "Скорее всего, АПВ барахлит: Макс говорил, что в его модели в ЦДЭС почему-то неуспешное АПВ приводит к повышению напряжения в узлах. Наверное, с этим как-то связано.":
            $ voltage_skachki_false_APV_cause = True
            show anton_alekseevich happy at resize_character with quick_dissolve
            anton_alekseevich "А-а-а, ну... {w}Ты тогда скажи ему, чтобы он там у себя АПВ подкрутил нормально. Нам эти скачки во время испытаний не хотелось бы наблюдать."

        "Видимо, кто-то опять из эксплуатационного отдела прогоняет SV-потоки через общую сеть. Вот эти напряжения в потоках и повышают кратковременно номинальное напряжение.":
            $ voltage_skachki_false_SV_cause = True
            show anton_alekseevich happy at resize_character with quick_dissolve
            anton_alekseevich "А-а-а, ну... {w}Я тогда звякну им, чтобы прекратили. Нам эти скачки во время испытаний не хотелось бы наблюдать."

    anton_alekseevich "Ну всё, можешь идти к Максу."
    
    main_character "Хорошо, буду на связи."

    hide anton_alekseevich with quick_dissolve
    scene black with dissolve
    stop music fadeout 1
    
    main_character_thoughts "Генераторный отдел... По словам наладчиков, там всё работает идеально." 
    main_character_thoughts "Но как инженер, я знаю: даже малейшая ошибка может привести к катастрофе." 
    main_character_thoughts "Помню, во время запуска нового проекта все тесты были пройдены, но мною была замечена крошечная аномалия в данных." 
    main_character_thoughts "Дополнительные проверки подтвердили — мы допустили ошибку в расчетах." 
    main_character_thoughts "Риск был устранён, и этот случай научил меня: в нашей работе мелочей не бывает."
    main_character_thoughts "Ладно, сначала загляну на полигон — нужно проверить детали происшествия."
    
    jump testing_ground

label testing_ground:
    scene bg nti_poligon at fullscreen with fade
    play music maks_theme

    main_character_thoughts "Испытательный полигон технологий транспортировки электроэнергии и распределенных интеллектуальных энергосистем."
    main_character_thoughts "Ого, сюда уже анкерные опоры вмонтировали для натурных испытаний. Давно же меня тут не было." 
    main_character_thoughts "Людей пока не видать в такую рань. Но кто точно уж с утра пораньше, чтобы подготовиться к испытаниям, так это Макс." 
    main_character_thoughts "Он, наверное, у себя в кабинете управления."

    scene bg maks_room at fullscreen with fade
    show maks norm at resize_character with quick_dissolve
    
    maks "О-о-о, какие люди! Отчего такое внимание к моей скромной персоне?"
    
    main_character_thoughts "Максим Романов, заведующий сектором моделирования электроэнергетических режимов и функциональных испытаний РЗА и ПА."
    main_character_thoughts "Он отвечает за проведение испытаний и сертификацию устройств релейной защиты." 
    main_character_thoughts "Макс известен своей ответственностью и тщательностью в работе - он всегда внимательно анализирует любой функционал устройства, чтобы выявить и устранить неисправности."
    
    maks "А, ты по поручению Антона Алексеевича. Да, в курсе об этом. Я уже просмотрел журнал событий и параметры нормального режима для этого терминала." 
    maks "Судя по записям, сработала максимальная токовая защита трансформатора блока, которая стоит со стороны высшего напряжения." 
    maks "Вероятно, это могло произойти из-за помех или вибраций в проводке, возникших во время недавних работ в помещении." 
    maks "Не исключено также, что при обновлении ПО как-то изменились параметры срабатывания защиты. Глянешь?"

    play sound take_1
    "Макс протягивает лист из распечатанного отчета."
    hide maks norm with quick_dissolve

    jump maks_task_1_menu

label maks_task_1_menu:
    $ special_case = False
    show maks_task_1:
        xpos 420
        ypos 30
        zoom 1.4

    menu:
        "Макс, тут ведь и так всё ясно. Если защита сработала, то всё работает правильно.":

            $ false_answer_count_for_character_reaction = false_answer_count_for_character_reaction + 1
            hide maks_task_1 with quick_dissolve

            
            if false_answer_count_for_character_reaction >= 2:
                show maks norm at resize_character with quick_dissolve

                maks "Ну ладно. Это уже не смешно."
                hide maks norm with quick_dissolve
            else:
                show maks laught at resize_character with quick_dissolve
                maks "Ха-ха-ха!"
                hide maks laught with quick_dissolve
                show maks norm at resize_character with quick_dissolve
                maks "Ты серьезно?"
                maks "Защита же сработала в нормальном режиме. Ну, может с небольшой перегрузкой."

                main_character "Ну да, ты прав. Тогда может быть..."

            hide maks norm with quick_dissolve

            jump maks_task_1_menu

        "При коэффициентах отстройки 1.2 и возврата 0.9, уставка равна 2 кА. Судя по журналу, МТЗ срабатывает при меньшем токе. Значит, уставка неверно загружена в терминал.":
            hide maks_task_1 with quick_dissolve
            $ false_answer_count_for_character_reaction = 0

            jump maks_task_1_true

        "Судя по журналу, МТЗ пускается при токе большем 1550 Ампер, хотя должна была пуститься и при 1501 Ампере. Значит, параметр срабатывания неверно загружен в терминал.":
            hide maks_task_1 with quick_dissolve
            main_character "А хотя подожди..."
            main_character_thoughts "Согласно методическим указаниям по расчету МТЗ трансформатора блока, коэффициент отстройки (Котс) принимается равным 1.2, а коэффициент возврата (Кв) 0.9."
            main_character_thoughts "Ток срабатывания МТЗ рассчитывается по формуле \"Iсз = (Котс * Iном тр-ра) / Кв.\""
            main_character_thoughts "Если измеряемый ток превышает рассчитанный Iсз, то защита должна пуститься, а затем сработать."
 
            $ false_answer_count_for_character_reaction = false_answer_count_for_character_reaction + 1

            jump maks_task_1_menu

label maks_task_1_true:
    show maks norm at resize_character with quick_dissolve
    
    maks "Вот оно как."
    maks "Параметры для тех терминалов же автоматически загружаем по скриптам из местного АРМа."
    maks "Видимо, обновление ПО как-то сказалось... Но это уже вопросы к программистам или системному администратору."

    main_character "Я же знаю нужные параметры срабатывания этой МТЗ."
    main_character "Могу через АРМ подключиться к нужным терминалам и проверить скрипты."
    
    maks "Тебе же нужны будут логин и пароль от учетной записи. После обновления наш системный администратор их поменяла." 
    maks "Кстати, насколько я знаю, Антон Алексеевич сказал ей перепроверить ЛВС того же сектора, где и нужный АРМ находится." 
    maks "Так что, как раз там скажешь ей, чтобы она дала тебе права доступа."

    "Вы показываете Максу схему, которую предоставил Антон Алексеевич."
    play sound take_1
    show anton_alekseevich_task_1:
            xpos 60
            ypos 40
            zoom 1.5
    main_character "МТЗ трансформатора блока должна работать только в том случае, когда Q2 находится в разомкнутом состоянии."
    main_character "Но по схеме мы такого не наблюдаем."
    main_character "Придется в скриптах проверить наличие функции блокировки МТЗ."
    main_character "Как вообще допустили проводить обновления ПО с таким косяком?"
    hide anton_alekseevich_task_1
    play sound take_1
    
    maks "Вопрос сисадмину. Это её зона ответственности."
    maks "А тебе что остаётся? Поправить скрипт, и дело с концом. Как же просто звучит..."
    maks "Хах! Даже анекдот вспомнился. Хочешь послушать?"

    main_character_thoughts "В последний раз от его шутки было как-то не по себе."

    hide maks norm with quick_dissolve    

    $ special_case = True
    menu:
        "Да, давай.":
            show maks norm at resize_character with quick_dissolve
            maks "Вызвали электрика на завод, где сломался трансформатор. Электрик походил вокруг него, что-то замерил, покрутил."
            maks "Потом щелкнул в нем какую-то деталь и трансформатор заработал. Всё это заняло не больше 5-ти минут."
            maks "Заказчик: \"Сколько стоят ваши услуги?\". Электрик: \"300 Евро\". Заказчик озадачено, но не растерявшись: \"Пришлите, пожалуйста, смету о выполненных ремонтных работах\"."
            maks "На следующий день заказчик получил смету: \"Смета на ремонтные работы: 1) Щелчок тумблера – 1 Евро; 2) Знание, где щелкнуть – 299 Евро\"."
            hide maks norm with quick_dissolve
            show maks laught at resize_character with quick_dissolve
            maks "Ха-ха-ха-ха!"
            hide maks laught with quick_dissolve
            show maks norm at resize_character with quick_dissolve
            maks "А-а-ах..."
        "Нет, не надо.":
            show maks norm at resize_character with quick_dissolve
            maks "Эх, многое теряешь."

    maks "Ну, ладно. Как поправишь, дай знать."
    maks "Я пока с ребятами из ремонтного отдела начну проводить осмотр генератора, ведь он работал в холостую какое-то время." 
    maks "Пока не убедимся, что с ним все в порядке, будем питаться от резервного источника."
    maks "Что же, наши цели ясны, задачи определены."
    maks "За работу!"

    hide maks norm with quick_dissolve
    scene black with dissolve
    
    jump generator_ARM

label generator_ARM:
    play music server_room_noise volume 0.7

    scene bg underground_corridor at fullscreen_option_2 with fade
    "Вы неторопливо идёте по коридору, ведущему в самое сердце офисного здания. Каждый шаг приближает Вас к серверной."
    "Воздух становится прохладнее, а шум работающих систем нарастает."
    main_character_thoughts "Обычно Татьяна Геннадьевна не спускается на самые нижние этажи, но её присутствие здесь говорит о том, что произошло что-то серьезное, требующее немедленного вмешательства."
    main_character_thoughts "Надеюсь, скрипты править недолго. Чувствовать на себе её взгляд, пока я разбираюсь в коде, - то ещё испытание."
    
    play sound open_steel_door
    scene bg computer_near_to_main_generator at fullscreen with fade
    play music server_room_noise volume 1.1
    show tatyana_georgeevna norm at resize_character_option_1 with quick_dissolve

    main_character_thoughts "В одном из залов, за нужным мне компьютером, стояла женщина с острым взглядом и непреклонной осанкой."
    main_character_thoughts "Её имя было известно всему коллективу - Татьяна Геннадьевна Жукова, системный администратор, чья строгость и непреклонность не знали границ."
    main_character_thoughts "Она была стражем информационной безопасности, охранником цифровых тайн корпорации. Но, видимо, в этот раз её система дала осечку."
    
    tatyana_gennadievna "Доброе утро. Что Вам нужно?"

    main_character "Доброе утро. Сегодня ложно сработала защита трансформатора."
    main_character "У меня есть предположение, что обновление ПО, которое мы проводили, затронуло работу скриптов, установленных на этой машине. Мне нужно проверить их."
    
    tatyana_gennadievna "Понятно. Я как раз закончила здесь свои дела. Можете заходить под своей учетной записью. Я их вернула на те, что были до обновления."
    
    hide tatyana_georgeevna norm with dissolve
    "В её словах не было ни малейшего намека на суету или смятение. Она медленно повернулась и покинула помещение." 
    "Её шаги звучали тихо и решительно, отражая внутреннюю уверенность и спокойствие." 
    main_character_thoughts "От её умения сохранять хладнокровие в любой ситуации, особенно при текущих обстоятельствах, вызывает у меня внутреннее напряжение." 
    main_character_thoughts "Всё настолько критично, что она сама посетила это помещение и не тратит времени на лишние разговоры, или такое поведение - признак скрытых мотивов и намерений?" 
    main_character_thoughts "В любом случае, мне сейчас нужно думать о другом."
    
    main_character_thoughts "Сейчас мне нужно взглянуть на скрипты."
    
    scene bg computer_near_to_main_generator_closer at fullscreen_option_2 with fade
    play music problem_solving volume 0.35

    main_character_thoughts "После авторизации под прежней учетной записью, в нужной файловой директории находятся скрипты, написанные на языке программирования Python." 
    main_character_thoughts "Среди них нужно найти те, которые отвечают за значение параметра срабатывания МТЗ и за блокировку этой защиты."
    
    main_character_thoughts "А вот и первый скрипт."
    
    play sound keyboard_typing
    main_character_thoughts "..."
    
    main_character_thoughts "Хм-м-м, в этой функции с первого взгляда не понять, что в ней происходит."

    jump python_task_1_menu

    
label python_task_1_menu:
    show python_task_1:
        xpos 550
        ypos 30
        zoom 1.15
    
    $ special_case = False
    
    menu:
        "Здесь считаются действующие значения токов и напряжений. Результаты вычислений выведутся в консоли.":
            $ false_answer_count_for_character_reaction = 0

            hide python_task_1 with quick_dissolve

            jump python_task_1_true
        
        "Здесь считаются действующие значения токов и напряжений. При попытке вывести результаты в консоль возникнет ошибка, так как переменные объявлены только в функции.":
            $ false_answer_count_for_character_reaction = false_answer_count_for_character_reaction + 1

            hide python_task_1 with quick_dissolve

            if false_answer_count_for_character_reaction >= 3:
                main_character_thoughts "Хмм... Интересно."
                main_character_thoughts "То, что я каждый раз прихожу к заведомо неверному умозаключению, называется самосаботажем или невротическим выбором?"
            else:
                main_character_thoughts "А-а-а, не-не-не..."
                main_character_thoughts "Переменные \"v_rms\" и \"i_rms\" инициализированы как глобальные, то есть они будут в области видимости всего скрипта."
                main_character_thoughts "Тогда ошибки не возникнет при выводе в консоль."

            jump python_task_1_menu

        "Здесь считаются действующие значения тока и напряжения срабатывания МТЗ. Результаты вычислений выведутся в консоли.":
            $ false_answer_count_for_character_reaction = false_answer_count_for_character_reaction + 1

            hide python_task_1 with quick_dissolve

            if false_answer_count_for_character_reaction >= 3:
                main_character_thoughts "Хмм... Интересно."
                main_character_thoughts "То, что я каждый раз прихожу к заведомо неверному умозаключению, называется самосаботажем или невротическим выбором?"
            else:
                main_character_thoughts "А, чтоб мой английский..."
                main_character_thoughts "\"rms\" же расшифровывается как \"root mean square\" - среднеквадратичное значение."
                main_character_thoughts "А будь это \"срабатыванием\", то было бы написано \"tripping\". Как-то так."
                main_character_thoughts "Тогда, в функции происходит что-то другое..."

            jump python_task_1_menu

label python_task_1_true:
    main_character_thoughts "Нет, это не то, что мне нужно."
    
    play sound keyboard_typing
    main_character_thoughts "..."

    main_character_thoughts "Вот это место! Мда-а-а, функцию надо переписать."

    jump python_task_2_menu

label python_task_2_menu:
    screen task_2_condition():
        frame:
            background "#000000"  # Цвет заливки
            xpadding 20
            ypadding 10
            xalign 0.5
            yalign 0.02
            has vbox
            text "Написать функцию, которая рассчитывает ток срабатывания МТЗ\nв зависимости от номинального тока трансформатора.\n\nКоэффициент отстройки = 1.2\nКоэффициент возврата = 0.9" text_align 0.5 xpos 0 ypos 0 size 30 color "#c96464"
    
    screen task_2_options():
        frame:
            background "#000000"  # Цвет заливки
            xpadding 20
            ypadding 0
            xalign 0.55
            yalign 0.35
            has vbox
            text '''
Вариант 1:
calc_trip_current = (lambda nom_current: 1.2 * nom_current / 0.9)
protection_trip_current = (calc_trip_current(1500))
           
Вариант 2:
def get_calc_trip_current():
    k_ots = 1.2
    k_v = 0.9
    nom_current = 1500
return k_ots * nom_current / k_v 
        
Вариант 3:
def get_calc_trip_current(nom_current, k_ots = 1.2, k_v = 0.9):
    protection_trip_current = (nom_current / k_ots * k_v)
return protection_trip_current''' xpos 0 ypos 0 font "fonts/couriernew.ttf" size 28 color "#c96464"
    
    show screen task_2_condition
    show screen task_2_options

    $ special_case = False

    menu:
        "Вариант 1":
            $ false_answer_count_for_character_reaction = 0
            hide screen task_2_condition with quick_dissolve
            hide screen task_2_options with quick_dissolve
            main_character_thoughts "Думаю, так. Лямбда-функция получилась гибкой: можно задавать любой номинальный ток для отстройки."

            jump python_task_2_true
        "Вариант 2":
            $ false_answer_count_for_character_reaction = false_answer_count_for_character_reaction + 1

            hide screen task_2_condition with quick_dissolve
            hide screen task_2_options with quick_dissolve

            if false_answer_count_for_character_reaction >= 3:
                main_character_thoughts "И всё-таки."
                main_character_thoughts "Я склоняюсь к тому, что страдаю невротическим выбором."
            else:
                main_character_thoughts "Как бы да, но..."
                main_character_thoughts "Функция должна быть универсальной. А в таком варианте жестко прописано значение номинального тока."
                main_character_thoughts "Лучше сделать так, чтобы этот ток поступал в функцию как аргумент."

            jump python_task_2_menu
        "Вариант 3":
            $ false_answer_count_for_character_reaction = false_answer_count_for_character_reaction + 1

            hide screen task_2_condition with quick_dissolve
            hide screen task_2_options with quick_dissolve

            if false_answer_count_for_character_reaction >= 3:
                main_character_thoughts "И всё-таки."
                main_character_thoughts "Я склоняюсь к тому, что страдаю невротическим выбором."
            else:
                main_character_thoughts "Блин."
                main_character_thoughts "Ток срабатывания же не так считается."

            jump python_task_2_menu

label python_task_2_true:
    main_character_thoughts "Отлично! Та-а-ак, теперь надо найти функцию блокировки МТЗ."
    
    play sound keyboard_typing
    
    main_character_thoughts "Вот она. Хм, она явно не правильно написана."

    jump python_task_3_menu

label python_task_3_menu:
    screen task_3_condition():
        frame:
            background "#000000"  # Цвет заливки
            xpadding 20
            ypadding 10
            xalign 0.5
            yalign 0
            has vbox
            text "Написать функцию, которая должна в переменную trip записать False, если выключатель\nQ2 замкнут (Q2_position = True), и записать True, если выключатель разомкнут\nи измеренный ток больше тока срабатывания." text_align 0.5 xpos 0 ypos 0 size 30 color "#c96464"
    
    screen task_3_options():
        frame:
            background "#000000"  # Цвет заливки
            xpadding 20
            ypadding 0
            xalign 0.55
            yalign 0.27
            has vbox
            text '''
Вариант 1:
def block_protection(Q2_position, protection_trip_current, measured_current, trip):
    if (protection_trip_current < measured_current and not Q2_position):
        trip = True
    else:
        trip = False
           
Вариант 2:
def block_protection(Q2_position, protection_trip_current, measured_current, trip):
    if (protection_trip_current < measured_current):
        trip = True
    else not Q2_position:
        trip = False 
        
Вариант 3:
def block_protection(Q2_position, protection_trip_current, measured_current, trip):
    if (protection_trip_current > measured_current):
        trip = True
    if not Q2_position:
        trip = False''' xpos 0 ypos 0 font "fonts/couriernew.ttf" size 28 color "#c96464"
    
    show screen task_3_condition
    show screen task_3_options

    $ special_case = False

    menu:
        "Вариант 1":
            $ false_answer_count_for_character_reaction = 0
            hide screen task_3_condition with quick_dissolve
            hide screen task_3_options with quick_dissolve
            main_character_thoughts "Вот так. Все условия чётко выполняются."

            jump python_task_3_true
        "Вариант 2":
            $ false_answer_count_for_character_reaction = false_answer_count_for_character_reaction + 1

            hide screen task_3_condition with quick_dissolve
            hide screen task_3_options with quick_dissolve

            if false_answer_count_for_character_reaction >= 3:
                main_character_thoughts "А если подобные невротические выборы мешают мне и в нормальной жизни?"
                main_character_thoughts "Да не, бред какой-то."
            else:
                main_character_thoughts "Ну, не-е-е..."
                main_character_thoughts "Тогда значение False будет неверно присваиваться."

            jump python_task_3_menu
        "Вариант 3":
            $ false_answer_count_for_character_reaction = false_answer_count_for_character_reaction + 1

            hide screen task_3_condition with quick_dissolve
            hide screen task_3_options with quick_dissolve

            if false_answer_count_for_character_reaction >= 3:
                main_character_thoughts "А если подобные невротические выборы мешают мне и в нормальной жизни?"
                main_character_thoughts "Да не, бред какой-то."
            else:
                main_character_thoughts "А, тут условие по току неверное."

            jump python_task_3_menu

label python_task_3_true:    
    main_character_thoughts "Вот и всё. Надо вернуться к шефу и сообщить ему, что с моей стороны всё готово."

    stop music fadeout 0.5

    scene black with dissolve
    
    jump director_office_after_generation

label director_office_after_generation:
    play sound door_closing

    scene bg nti_director_room at fullscreen with fade

    play music anton_alekseevich_theme

    show anton_alekseevich happy at resize_character with quick_dissolve 

    anton_alekseevich "Проблема в обновлении ПО? Черт возьми, их же проверяли несколько отделов. Карина лично отслеживала их продвижение, и в итоге их все утвердили."
    
    anton_alekseevich "Та-а-ак, это дело я беру на себя." 
    
    anton_alekseevich "Тебе нужно идти на подстанцию «Юго-западная». Мне позвонили оттуда буквально только что. Говорят, что там произошел отказ защит." 
    anton_alekseevich "Судя по тому, что мне сказали, ситуация схожа с нашей. К тому же, мы еще неделю назад интегрировали у них наши разработки." 
    anton_alekseevich "Возможно, отказ случился по нашей вине, но хочу, чтобы этот вопрос был взят под твой контроль."
    
    stop music
    tatyana_gennadievna "Антон Алексеевич!"

    transform slide_right:
        linear 0.7 xalign 0.8

    show anton_alekseevich happy at slide_right

    transform left_mirrored:
        xzoom -1.0
        xalign 0.2
        yalign 1.15
        zoom 0.92
    
    show tatyana_georgeevna norm at left_mirrored with dissolve

    play sound door_closing
    
    tatyana_gennadievna "Прекрасно, что вы оба здесь."
    
    tatyana_gennadievna "Я внимательно изучила данные из журналов событий, отслеживая временной диапазон, когда происходило обновление программного обеспечения устройств."
    
    tatyana_gennadievna "В результате моего анализа, я обнаружила ключевые моменты, которые помогли мне лучше понять основные моменты в процессе обновления."
    
    tatyana_gennadievna "На основании этого я могу сделать следующий вывод."

    show anton_alekseevich serious at slide_right with quick_dissolve
    
    anton_alekseevich "..."
    
    main_character "..."
    
    tatyana_gennadievna "Среди нас завёлся саботажник."
    
    anton_alekseevich "..."
    pause 1.5
    anton_alekseevich "Вы уверены?"

    play music problem_solving volume 0.35
    
    tatyana_gennadievna "Абсолютно. Ввод изменений такого уровня доступен только внутреннему персоналу. Непреднамеренные действия, влекущие к таким последствиям исключены, так как они бы пресеклись на одном из звеньев согласования."
    tatyana_gennadievna "Отсюда мы можем заключить, что некто среди нашего персонала смог получить ключи доступа, позволяющие обойти фактические этапы согласования и произвести несанкционированное изменение в наши системы."
    anton_alekseevich "Вы смотрели записи с камер? Можем сопоставить место и время изменений по несанкционированному изменению в журнале событий, чтобы выявить, кто это был?"
    
    tatyana_gennadievna "На это уйдет какое-то время. К тому же, виновником может быть не тот, кто непосредственно ввел изменения, а тот, кто отдал соответствующее распоряжение."
    
    anton_alekseevich "Понял. Надо сейчас же этим заняться." 
    anton_alekseevich "Так, а ты пока иди на подстанцию." 
    show anton_alekseevich happy at slide_right with quick_dissolve
    anton_alekseevich "Уверен, когда ты вернешься, мы уже все выясним и уладим."
    
    main_character "Принято. Если выяснится, что защиты на подстанции не сработали по вине нашего ПО, то постараюсь сгладить углы."
    
    scene black with dissolve

    stop music fadeout 1.0

    main_character_thoughts "Выходя из кабинета, я ощутил холодный взгляд Татьяны Геннадьевны. Неужели она меня в чём-то подозревает?"
    
    jump substation_kpp