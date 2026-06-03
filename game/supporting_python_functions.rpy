init python:
    import re

    # Нормальная матрица (без изменений)
    normal_matrix = ColorMatrix([
        1.0, 0.0, 0.0, 0.0,
        0.0, 1.0, 0.0, 0.0,
        0.0, 0.0, 1.0, 0.0,
        0.0, 0.0, 0.0, 1.0
    ])

    # Ярче на 50%
    bright_matrix = ColorMatrix([
        1.5, 0.0, 0.0, 0.0,
        0.0, 1.5, 0.0, 0.0,
        0.0, 0.0, 1.5, 0.0,
        0.0, 0.0, 0.0, 1.0
    ])

## Для последней задачи первого акта ####################################################################

    # Правильная последовательность enable_pump(75) mix_chemicals(2) start_cooling(45)

    def validate_command(cmd):
        patterns = [
            r"^enable_pump\(\d+\)$",
            r"^mix_chemicals\(\d+\)$",
            r"^start_cooling\(\d+\)$"
        ]
        if any(re.match(p, cmd) for p in patterns):
            return None
        else:
            return f"ERROR: Команда '{cmd}' не распознана. Введите доступные функции."

    def check_diapasons(cmd):
        match = re.match(r"([a-zA-Z_]+)\((\d+)\)", cmd)
        command_name = match.group(1)
        value = int(match.group(2))

        valid_ranges = {
            "enable_pump": (73, 79),
            "mix_chemicals": (2, 2),
            "start_cooling": (40, 48)
        }

        # Проверка диапазонов
        error_messages = {
            "enable_pump": {
                "low": "ERROR: Застой жидкости в насосе! Увеличьте мощность насоса.",
                "high": "ERROR: Перегруз насоса! Уменьшите мощность насоса."
            },
            "mix_chemicals": {
                "low": "ERROR: Недостаточное соотношение хладогента! Увеличьте величину соотношения.",
                "high": "ERROR: Критическое соотношение хладогента! Уменьшите величину соотношения."
            },
            "start_cooling": {
                "low": "ERROR: Недостаточно времени на охлаждение! Увеличьте длительность охлаждения.",
                "high": "ERROR: Критическое переохлаждение жидкости! Возможно повреждение труб! Уменьшите длительность охлаждения."
            }
        }

        min_val, max_val = valid_ranges[command_name]
        if value < min_val:
            return error_messages[command_name]["low"] + " Значение должно быть выше " + str(value) + ". Введёные команды очищены."
        if value > max_val:
            return error_messages[command_name]["high"] + " Значение должно быть меньше " + str(value) + ". Введёные команды очищены."
        return None

    def check_sequence(commands):
        patterns = {
            "enable_pump": r"^enable_pump\((\d+)\)$",
            "mix_chemicals": r"^mix_chemicals\((\d+)\)$",
            "start_cooling": r"^start_cooling\((\d+)\)$"
        }

        # Проверка на дублирование
        if len(set(commands)) != len(patterns):
            return "ERROR: Обнаружены повторяющиеся команды."

        # Распознавание команд и их аргументов
        parsed = []
        for cmd in commands:
            matched = False
            for key, pattern in patterns.items():
                match = re.match(pattern, cmd)
                if match:
                    value = int(match.group(1))
                    parsed.append((key, value))
                    matched = True
                    break
            if not matched:
                return f"ERROR: Команда '{cmd}' не распознана. Введите доступные функции."
                

        # Проверка порядка
        expected_order = ["enable_pump", "mix_chemicals", "start_cooling"]
        actual_order = [item[0] for item in parsed]

        if actual_order != expected_order:
            if actual_order[0] == "mix_chemicals":
                return "ERROR: Хладагент застаивается в трубках! Насос должен запускаться первым. Измените порядок команд. Введёные команды очищены."
            elif actual_order[1] == "start_cooling":
                return "ERROR: Химикаты не успеют смешаться до подачи воды! Измените порядок команд. Введёные команды очищены."
            elif actual_order[0] == "start_cooling":
                return "ERROR: Химикаты не успеют смешаться до подачи воды! Измените порядок команд. Введёные команды очищены."
            else:
                return "ERROR: Нарушен порядок команд!"

        # # Проверка диапазонов
        # error_messages = {
        #     "enable_pump": {
        #         "low": "ERROR: Застой жидкости в насосе! Увеличьте мощность насоса.",
        #         "high": "ERROR: Перегруз насоса! Уменьшите мощность насоса."
        #     },
        #     "mix_chemicals": {
        #         "low": "ERROR: Недостаточное соотношение хладогента! Увеличьте величину соотношения.",
        #         "high": "ERROR: Критическое соотношение хладогента! Уменьшите величину соотношения."
        #     },
        #     "start_cooling": {
        #         "low": "ERROR: Недостаточно времени на охлаждение! Увеличьте длительность охлаждения.",
        #         "high": "ERROR: Критическое переохлаждение жидкости! Возможно повреждение труб! Уменьшите длительность охлаждения."
        #     }
        # }

        # for key, value in parsed:
        #     min_val, max_val = valid_ranges[key]
        #     if value < min_val:
        #         return error_messages[key]["low"] + " Значение должно быть выше " + str(value) + ". Введёные команды очищены."
        #     if value > max_val:
        #         return error_messages[key]["high"] + " Значение должно быть меньше " + str(value) + ". Введёные команды очищены."

        # Все проверки пройдены
        return None 

    