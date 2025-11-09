from deps.address_book import AddressBook, Record


def input_error(func):
    """
    Decorator that handles common user input errors for wrapped functions.
    """

    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except (ValueError, IndexError):
            return "Invalid command usage. Please see the correct usage and try again"

    return inner


@input_error
def parse_input(user_input):
    """
    Parse user input into a command and its arguments.
    """
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args


@input_error
def add_contact(args: list[str], book: AddressBook):
    name, phone, *_ = args
    record = book.find(name)
    message = "Contact updated."

    if record is None:
        record = Record(name)
        book.add_record(record)
        message = "Contact added."
    if phone:
        record.add_phone(phone)
    return message


@input_error
def change_contact(args: list[str], book: AddressBook):
    """
    Change an existing contact's phone number.
    """
    name, old_phone, new_phone, *_ = args

    record = book.find(name)
    if record is None:
        return "Contact does not exist."

    record.edit_phone(old_phone, new_phone)
    return "Contact updated."


@input_error
def show_phone(args: list[str], book: AddressBook):
    """
    Show a contact's phone numbers by name.
    """

    (name,) = args

    record = book.find(name)
    if record is None:
        return "Contact does not exist."

    return record.phones_str


def show_all(book: AddressBook) -> str:
    """
    Display all records in the address book.
    """
    results = []
    for record in book.data.values():
        phone = record.phones_str
        result = f"{record.name} {phone}"
        results.append(result)
    return "\n".join(results)


@input_error
def add_birthday(args: list[str], book: AddressBook) -> str:
    name, birthday, *_ = args

    record = book.find(name)
    if record is None:
        return "Record with that name doesn't exist."

    record.add_birthday(birthday)
    return "Birthday is added."


@input_error
def show_birthday(args: list[str], book: AddressBook) -> str:
    name, *_ = args

    record = book.find(name)
    if record is None:
        return "Record with that name doesn't exist."

    if record.birthday is None:
        return "A birthday for this contact is not set."

    return record.birthday.strftime("%d.%m.%Y")


def birthdays(book: AddressBook) -> str:
    upcoming_birthdays = book.get_upcoming_birthdays()
    result = []

    for ubirthday in upcoming_birthdays:
        result.append(f"{ubirthday['name']} {ubirthday['congratulation_date']}\n")

    return "".join(result)
