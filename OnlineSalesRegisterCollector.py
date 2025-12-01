import datetime


class OnlineSalesRegisterCollector:

    def __init__(self):
        self.__name_items = []
        self.__number_items = 0
        self.__item_price = {'чипсы': 50, 'кола': 100, 'печенье': 45, 'молоко': 55, 'кефир': 70}
        self.__tax_rate = {'чипсы': 20, 'кола': 20, 'печенье': 20, 'молоко': 10, 'кефир': 10}

    @property
    def name_items(self):
        return self.__name_items

    @property
    def number_items(self):
        return self.__number_items

    def add_item_to_cheque(self, name):
        try:
            if len(name) == 0 or len(name) > 40:
                raise ValueError('Нельзя добавить товар, если в его названии нет символов или их больше 40')
            if name not in self.__item_price:
                raise NameError('Позиция отсутствует в товарном справочнике')
            self.__name_items.append(name)
            self.__number_items += 1
        except ValueError as e:
            print(e)
        except NameError as e:
            print(e)

    def delete_item_from_check(self, name):
        try:
            if name not in self.__name_items:
                raise NameError('Позиция отсутствует в чеке')
            self.__name_items.remove(name)
            self.__number_items -= 1
        except NameError as e:
            print(e)

    def check_amount(self):
        total = []
        for item in self.__name_items:
            total.append(self.__item_price[item])

        total_sum = sum(total)
        if self.__number_items > 10:
            total_sum *= 0.9

        return total_sum

    def twenty_percent_tax_calculation(self):
        total = []
        for item in self.__name_items:
            if item in self.__tax_rate and self.__tax_rate[item] == 20:
                total.append(self.__item_price[item])

        nds = sum(total) * 0.2
        if self.__number_items > 10:
            nds *= 0.9

        return nds

    def ten_percent_tax_calculation(self):
        total = []
        for item in self.__name_items:
            if item in self.__tax_rate and self.__tax_rate[item] == 10:
                total.append(self.__item_price[item])

        nds = sum(total) * 0.1
        if self.__number_items > 10:
            nds *= 0.9

        return nds

    def total_tax(self):

        return self.ten_percent_tax_calculation() + self.twenty_percent_tax_calculation()

    @staticmethod
    def get_telephone_number(telephone_number):
        try:
            if type(telephone_number) != int:
                raise ValueError('Необходимо ввести цифры')
            if len(str(telephone_number)) > 10:
                raise ValueError('Необходимо ввести 10 цифр после "+7"')
            return f"+7{telephone_number}"
        except ValueError as e:
            print(e)
        return False
