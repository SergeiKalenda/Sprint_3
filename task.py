import datetime

class OnlineSalesRegisterCollector:

    def __init__(self):
        self.__name_items = []
        self.__number_items = 0
        self.__item_price = {
            'чипсы': 50, 'кола': 100, 'печенье': 45,
            'молоко': 55, 'кефир': 70
        }
        self.__tax_rate = {
            'чипсы': 20, 'кола': 20, 'печенье': 20,
            'молоко': 10, 'кефир': 10
        }

    # 1. Геттеры
    @property
    def name_items(self):
        """Возвращает список товаров в чеке."""
        return self.__name_items

    @property
    def number_items(self):
        """Возвращает количество товаров в чеке."""
        return self.__number_items

    # 2. Добавление товара в чек
    def add_item_to_cheque(self, name):
        """Добавляет товар с названием name в чек."""
        if len(name) == 0 or len(name) > 40:
            raise ValueError(
                'Нельзя добавить товар, если в его названии нет символов или их больше 40'
            )
        if name not in self.__item_price:
            raise NameError('Позиция отсутствует в товарном справочнике')
        self.__name_items.append(name)
        self.__number_items += 1

    # 3. Удаление товара из чека
    def delete_item_from_check(self, name):
        """Удаляет товар с названием name из чека."""
        if name not in self.__name_items:
            raise NameError('Позиция отсутствует в чеке')
        self.__name_items.remove(name)
        self.__number_items -= 1

    # 4. Общая стоимость товаров с учётом скидки
    def check_amount(self):
        """Возвращает общую сумму чека (со скидкой 10%, если товаров > 10)."""
        total = sum(self.__item_price[item] for item in self.__name_items)
        if self.__number_items > 10:
            total *= 0.9
        return total

    # 5. НДС для товаров со ставкой 20%
    def twenty_percent_tax_calculation(self):
        """Возвращает сумму НДС (20%) для товаров с соответствующей ставкой."""
        twenty_items = [
            item for item in self.__name_items
            if self.__tax_rate[item] == 20
        ]
        total = sum(self.__item_price[item] for item in twenty_items)
        if self.__number_items > 10:
            total *= 0.9
        return total * 0.2

    # 6. НДС для товаров со ставкой 10%
    def ten_percent_tax_calculation(self):
        """Возвращает сумму НДС (10%) для товаров с соответствующей ставкой."""
        ten_items = [
            item for item in self.__name_items
            if self.__tax_rate[item] == 10
        ]
        total = sum(self.__item_price[item] for item in ten_items)
        if self.__number_items > 10:
            total *= 0.9
        return total * 0.1

    # 7. Общая сумма НДС
    def total_tax(self):
        """Возвращает общую сумму НДС по чеку."""
        return self.twenty_percent_tax_calculation() + self.ten_percent_tax_calculation()

    # 8. Статический метод для получения номера телефона
    @staticmethod
    def get_telephone_number(telephone_number):
        """
        Возвращает полный номер телефона в формате +7XXXXXXXXXX.
        Принимает целое число из 10 цифр.
        """
        if not isinstance(telephone_number, int):
            raise ValueError('Необходимо ввести цифры')
        if len(str(telephone_number)) > 10:
            raise ValueError('Необходимо ввести 10 цифр после "+7"')
        return f'+7{telephone_number}'
