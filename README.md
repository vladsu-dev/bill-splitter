# Bill Splitter

[![Tests](https://github.com/vladsu-dev/bill-splitter/actions/workflows/tests.yml/badge.svg)](https://github.com/vladsu-dev/bill-splitter/actions/workflows/tests.yml)

Консольный калькулятор, который делит счёт из ресторана между друзьями. Можно включить режим «счастливчика»: случайный друг платит ноль, а остальные делят счёт между собой.

## Возможности

- ввод количества друзей и их имён;
- равное деление счёта с округлением до копеек;
- режим **Who is lucky?** — случайный выбор через `random.choice`;
- корректная обработка отрицательного счёта и компании из одного человека;
- понятный отказ, если друзей `0` или меньше.

## Запуск

Нужен только Python 3.10+ (стандартная библиотека).

```bash
python bill_splitter.py
```

Пример сессии:

```text
Enter the number of friends joining (including you):
3

Enter the name of every friend (including you), each on a new line:
Alice
Bob
Charlie

Enter the total bill value:
100

Do you want to use the "Who is lucky?" feature? Write Yes/No:
Yes

Bob is the lucky one!

{'Alice': 50.0, 'Bob': 0, 'Charlie': 50.0}
```

Если ответить `No`, сумма делится поровну между всеми.

## Как устроено

Вся арифметика вынесена в чистую функцию `split_bill(bill, names, lucky=None)`, а `main()` отвечает только за диалог с пользователем. Спасибо такому разделению тесты проверяют логику без запуска интерактивного ввода.

```text
bill-splitter/
├── bill_splitter.py
├── tests/test_bill_splitter.py
└── README.md
```

## Тесты

```bash
python -m unittest discover -s tests -v
```

Покрыты: округление, точное деление, счастливчик, отрицательный счёт, единственный участник, дублирующиеся имена.

## Чему научился

- работать со словарями и генераторами словарей;
- выбирать случайный элемент через `random`;
- округлять денежные суммы через `round`;
- отделять бизнес-логику от ввода-вывода, чтобы её можно было тестировать.

Проект выполнен в рамках курса **Python Developer** на [Hyperskill](https://hyperskill.org/).

## Лицензия

[MIT](LICENSE) © 2026 Vladislav Subarev.
