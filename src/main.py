import sys
import os
from parser import parser
from converter import Converter


def main():
    if len(sys.argv) != 2:
        print("Конвертер учебного конфигурационного языка (вариант 15)")
        print("Использование: python main.py <выходной_файл.yaml>")
        print("Входные данные читаются из стандартного ввода (stdin)")
        print("\nПример:")
        print('  echo "port is 8080" | python main.py config.yaml')
        print('  type config.ucl | python main.py output.yaml')
        sys.exit(1)

    output_file = sys.argv[1]

    try:
        # Чтение из stdin
        input_data = sys.stdin.read()

        if not input_data:
            print("Ошибка: нет входных данных")
            sys.exit(1)

        # Парсинг
        ast = parser.parse(input_data)
        if ast is None:
            print("Ошибка: не удалось разобрать входные данные")
            sys.exit(1)

        # Конвертация
        converter = Converter()
        data = converter.convert(ast)
        yaml_output = converter.to_yaml(data)

        # Запись в файл
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(yaml_output)

        print(f" Конфигурация успешно сохранена в {output_file}")
        print(f" Обработано {len(ast)} элементов конфигурации")

    except Exception as e:
        print(f" Ошибка: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()