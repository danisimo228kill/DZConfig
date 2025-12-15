import yaml
from evaluator import Evaluator


class Converter:
    def __init__(self):
        self.evaluator = Evaluator()
        self.constants = {}
        self.data = {}

    def convert(self, ast):

        print(f"Converting AST: {ast}")

        # Сначала собираем все константы (без вычисления выражений)
        for stmt in ast:
            if stmt[0] == 'const':
                name = stmt[1]
                value = stmt[2]

                if isinstance(value, tuple) and value[0] == 'const_expr':

                    self.constants[name] = ('expr', value[1])
                else:
                    # Простое значение
                    self.constants[name] = value

        print(f"Collected constants: {self.constants}")

        # Устанавливаем простые константы в вычислитель
        simple_constants = {k: v for k, v in self.constants.items()
                            if not isinstance(v, tuple)}
        self.evaluator.set_constants(simple_constants)


        for stmt in ast:
            if stmt[0] == 'const':
                name = stmt[1]
                value = stmt[2]

                if isinstance(value, tuple) and value[0] == 'const_expr':
                    # Вычисляем выражение
                    expr_str = value[1]
                    print(f"Evaluating expression for {name}: {expr_str}")
                    value = self.evaluator.evaluate(expr_str)
                    print(f"Result: {value}")

                self.data[name] = value

            elif stmt[0] == 'array':
                self.data['array'] = stmt[1]

        print(f"Final data: {self.data}")
        return self.data

    def to_yaml(self, data):

        return yaml.dump(data, default_flow_style=False, allow_unicode=True, sort_keys=False)