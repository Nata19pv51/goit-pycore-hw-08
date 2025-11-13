from basic_fields import Name, Phone, Birthday


class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []
        self.birthday = None

    def add_phone(self, phone):
        p = Phone(phone)
        if p:
            self.phones.append(p)
            return self.phones

    def check_phone_entry(self, phone):
        for index, p in enumerate(self.phones):
            if p.value == phone:
                return index
        return -1

    def find_phone(self, phone):
        index = self.check_phone_entry(phone)
        if index >= 0:
            return self.phones[index]

    def remove_phone(self, phone):
        index = self.check_phone_entry(phone)
        if index >= 0:
            self.phones.remove(self.phones[index])
            return True

    def edit_phone(self, old_phone, new_phone):
        index = self.check_phone_entry(old_phone)
        if index >= 0:
            new_phone_obj = Phone(new_phone)
            self.phones[index] = new_phone_obj
            return self.phones
        raise ValueError(f"Phone {old_phone} not found")

    def add_birthday(self, birthday):
        self.birthday = Birthday(birthday)

    def __str__(self):
        return f"{self.name.value}  |  phones: {', '.join(p.value for p in self.phones)}  |  birthday: {self.birthday}"
