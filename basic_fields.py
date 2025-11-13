from datetime import datetime
import re


class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)


class Name(Field):
    def __init__(self, value):
        if not value:
            raise ValueError("Name cannot be empty")
        super().__init__(value)


class Phone(Field):
    def __init__(self, value):
        phone = re.sub(r"\D", "", value)
        if phone == "":
            raise ValueError("Phone number cannot be empty")

        if not (phone.isdigit() and len(phone) == 10):
            raise ValueError(
                f"""Phone number must be 10 digits and contain only digits""")

        super().__init__(phone)


class Birthday(Field):
    format_date = "%d.%m.%Y"
    show_date = "DD.MM.YYYY"

    def __init__(self, value):
        date_value = datetime.strptime(value, "%d.%m.%Y").date()

        if date_value is None:
            raise ValueError(f"Invalid date format. Use {Birthday.show_date}")

        super().__init__(date_value)

    def __str__(self):
        return self.value.strftime(Birthday.format_date)
