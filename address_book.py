from collections import UserDict
from datetime import datetime
from datetime import timedelta


class AddressBook(UserDict):

    def add_contact(self, record):
        self.data[record.name.value] = record

    def find(self, name):
        if name in self.data:
            return self.data[name]
        return None

    def delete(self, name):

        if name in self.data:
            self.data.pop(name)
            return self.data

        return None

    def get_upcoming_birthdays(self, days):
        # Get today date:
        today_date = datetime.today().date()

        # Determine what day of the year it is:
        today_number_day_of_year = today_date.timetuple().tm_yday

        upcoming_birthdays = []

        # Pass through users list and get every dictionary:
        for record in self.data.values():
            # birthday = datetime.strptime(record.birthday.value, "%Y.%m.%d").date()
            if record.birthday:
                birthday = record.birthday.value.replace(today_date.year)
                birthday_number_day_of_year = birthday.timetuple().tm_yday

                congrat_dict = dict()

                if today_date.weekday() == 0:
                    # Determine if the birthday was on Sunday (yesterday). It true -> congrate today:
                    if birthday_number_day_of_year == (today_number_day_of_year - 1) or birthday_number_day_of_year == (today_number_day_of_year - 2):
                        congrat_dict["name"] = record.name.value
                        congrat_dict["congratulation_date"] = today_date.strftime(
                            "%Y-%m-%d")
                        upcoming_birthdays.append(congrat_dict)

                if (birthday_number_day_of_year >= today_number_day_of_year) and (birthday_number_day_of_year <= (today_number_day_of_year + days)):
                    if birthday.weekday() == 5:
                        congrat_dict["name"] = record.name.value
                        congrat_date = birthday + timedelta(days=2)
                        congrat_dict["congratulation_date"] = congrat_date.strftime(
                            "%Y-%m-%d")
                        upcoming_birthdays.append(congrat_dict)
                    elif birthday.weekday() == 6:
                        congrat_dict["name"] = record.name.value
                        congrat_date = birthday + timedelta(days=1)
                        congrat_dict["congratulation_date"] = congrat_date.strftime(
                            "%Y-%m-%d")
                        upcoming_birthdays.append(congrat_dict)
                    else:
                        congrat_dict["name"] = record.name.value
                        congrat_dict["congratulation_date"] = birthday.strftime(
                            "%Y-%m-%d")
                        upcoming_birthdays.append(congrat_dict)

        return upcoming_birthdays
