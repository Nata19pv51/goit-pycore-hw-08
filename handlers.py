from basic_fields import Birthday
from record import Record
from address_book import AddressBook


def input_error(func):
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError as e:
            return f"Error: {str(e)}"
        except KeyError:
            return "The Contact was not found."
        except ValueError:
            return "Enter the argument for the command"
        except IndexError:
            return "You are trying to access an item that does not exist!"
        except AttributeError:
            return "This item does not exist"
    return inner


@input_error
def add_contact(args, book: AddressBook):
    if len(args) < 2:
        return f"Error: \"add\" command requires name and phone"

    name, phone, *_ = args
    record = book.find(name)
    message = "Contact updated."
    if record is None:
        record = Record(name)
        book.add_contact(record)
        message = "Contact added."

    if phone:
        if record.find_phone(phone):
            return f"Phone number {phone} already exists for {name}"

        record.add_phone(phone)

    return message


@input_error
def update_contact(args, book: AddressBook):
    if len(args) < 3:
        return (f"Error: The command requires a name, old phone number and a new phone number")
    name, old_phone, new_phone, *_ = args
    record = book.find(name)
    message = "Phone updated"
    record.edit_phone(old_phone, new_phone)
    return message


def all_contacts(book: AddressBook):
    if not book.data:
        return "No contacts found."
    return "\n".join(str(record) for record in book.data.values())


@input_error
def one_contact(args, book: AddressBook):
    if len(args) < 1:
        return f"Error: \"phone\" command requires a name"
    name = args[0]
    record = book.find(name)
    phones = " | ".join(
        p.value for p in record.phones) if record.phones else "no phones"
    message = f"{record.name}: {phones}"
    return message


@input_error
def add_birthday(args, book: AddressBook):
    if len(args) < 2:
        return (
            f"Error: add-birthday command requires a name and a birthday (DD.MM.YYYY)"
        )
    name, birthday, *_ = args
    record = book.find(name)
    record.add_birthday(birthday)
    return f"Birthday added for {name}: {birthday}"


@input_error
def show_birthday(args, book: AddressBook):
    if len(args) < 1:
        return f"Error: show-birthday command requires a name"

    name = args[0]
    record = book.find(name)
    return (
        f"{name}: {record.birthday}"
        if record.birthday
        else f"{name} has no birthday."
    )


@input_error
def birthdays(args, book: AddressBook):
    days = 7
    if len(args) > 0:
        try:
            days = int(args[0])
        except ValueError:
            return f"Please input valid number for \"birthdays\" command"

    upcoming = book.get_upcoming_birthdays(days=days)
    if not upcoming:
        return f"No birthdays in the next {days} days."

    line = []
    for name_date in upcoming:
        line.append(
            f"{name_date["name"]}: {name_date["congratulation_date"]}"
        )

    return "\n".join(line)
