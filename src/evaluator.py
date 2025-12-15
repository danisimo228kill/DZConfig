import re


class Evaluator:
    def __init__(self):
        self.constants = {}

    def set_constants(self, constants):
        self.constants = constants

    def evaluate(self, expr_str):
        """Простое вычисление выражений"""
        print(f"EVAL START: '{expr_str}'")
        print(f"  Constants: {self.constants}")

        # Копируем выражение
        expr = expr_str

        # 1. Вычисляем abs(x) - СНАЧАЛА, перед заменой констант!
        expr = self._evaluate_abs(expr)
        print(f"  After abs(): '{expr}'")

        # 2. Вычисляем max(a,b,...)
        expr = self._evaluate_max(expr)
        print(f"  After max(): '{expr}'")

        # 3. Теперь безопасно заменяем константы (только отдельные слова)
        expr = self._replace_constants_safely(expr)
        print(f"  After safe constant replacement: '{expr}'")

        # 4. Вычисляем сложение
        result = self._evaluate_addition(expr)

        print(f"EVAL END: '{expr_str}' -> {result}")
        return result

    def _evaluate_abs(self, expr):
        """Вычисляет abs(x), учитывая что x может быть константой"""
        while 'abs(' in expr:
            match = re.search(r'abs\(([^)]+)\)', expr)
            if match:
                arg_str = match.group(1).strip()
                # Сначала заменяем константы в аргументе
                arg_with_constants = self._replace_constants_safely(arg_str)
                # Вычисляем аргумент
                try:
                    if '.' in arg_with_constants:
                        arg_val = float(arg_with_constants)
                    else:
                        arg_val = int(arg_with_constants)
                    result = abs(arg_val)
                    expr = expr.replace(match.group(0), str(result))
                    print(f"  Evaluated abs({arg_str}) -> abs({arg_with_constants}) = {result}")
                except:
                    expr = expr.replace(match.group(0), "0")
        return expr

    def _evaluate_max(self, expr):
        """Вычисляет max(a,b,...), учитывая что аргументы могут быть константами"""
        while 'max(' in expr:
            match = re.search(r'max\(([^)]+)\)', expr)
            if match:
                args_str = match.group(1)
                args = []
                # Обрабатываем каждый аргумент отдельно
                for arg in args_str.split(','):
                    arg = arg.strip()
                    # Сначала заменяем константы в аргументе
                    arg_with_constants = self._replace_constants_safely(arg)
                    try:
                        if '.' in arg_with_constants:
                            args.append(float(arg_with_constants))
                        else:
                            args.append(int(arg_with_constants))
                    except:
                        args.append(0)

                if args:
                    result = max(args)
                else:
                    result = 0

                expr = expr.replace(match.group(0), str(result))
                print(f"  Evaluated max({args_str}) -> max({args}) = {result}")
        return expr

    def _replace_constants_safely(self, expr):
        """Безопасно заменяет константы, не ломая другие слова"""
        result = expr

        # Сортируем по длине имени (от самых длинных к самым коротким)
        for name, value in sorted(self.constants.items(), key=lambda x: -len(x[0])):
            # Заменяем только если имя окружено не-буквами
            # Регулярное выражение: \b - граница слова
            pattern = r'\b' + re.escape(name) + r'\b'
            result = re.sub(pattern, str(value), result)

        return result

    def _evaluate_addition(self, expr):
        """Вычисляет сложение"""
        if '+' in expr:
            parts = expr.split('+')
            total = 0
            for part in parts:
                part = part.strip()
                try:
                    if '.' in part:
                        total += float(part)
                    else:
                        total += int(part)
                except:
                    pass
            print(f"  Evaluated addition: {total}")
            return total
        else:
            # Просто число
            try:
                if '.' in expr:
                    return float(expr)
                else:
                    return int(expr)
            except:
                return 0