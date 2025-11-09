from collections import UserDict
from datetime import datetime, timedelta
from deps.filelds import Birthday, Name, Phone
from typing import TypedDict

type ContactName = str


class UpcomingBirthday(TypedDict):
    name: str
    congratulation_date: str


class Record:
    def __init__(self, name: str):
        self.name: Name = Name(name)
        self.__phones: list[Phone] = []
        self.__birthday: Birthday | None = None

    @property
    def phones_str(self) -> str:
        return "; ".join(p.value for p in self.__phones)

    @property
    def birthday(self) -> datetime | None:
        return None if self.__birthday is None else self.__birthday.value

    def add_phone(self, phone: str):
        self.__phones.append(Phone(phone))

    def find_phone(self, phone: str) -> Phone | None:
        for phone_inst in self.__phones:
            if phone_inst.value == phone:
                return phone_inst
        return None

    def remove_phone(self, phone: str):
        phone_inst = self.find_phone(phone)
        if phone_inst:
            self.__phones.remove(phone_inst)

    def edit_phone(self, old_phone: str, new_phone: str) -> None:
        phone_inst = self.find_phone(old_phone)
        if phone_inst:
            phone_inst.value = new_phone

    def add_birthday(self, birthday: str) -> None:
        self.__birthday = Birthday(birthday)

    def __str__(self):
        return f"Contact name: {self.name.value}, phones: {self.phones_str}"


class AddressBook(UserDict[ContactName, Record]):
    """
    Address book class to manage multiple records.

    Inherits from UserDict to utilize dictionary functionalities,
    where keys are contact names and values are Record instances.
    """

    def add_record(self, record: Record) -> None:
        self.data[record.name.value] = record

    def find(self, name: str) -> Record | None:
        if name in self.data:
            return self.data[name]
        return None

    def delete(self, name: str) -> None:
        del self.data[name]

    def get_upcoming_birthdays(self) -> list[UpcomingBirthday]:
        """
        Gets a list of users with upcoming birthdays within the next 7 days.
        If a birthday falls on a weekend, it is moved to the next Monday.
        Returns a list of dictionaries with "name" and "congratulation_date",
        where "congratulation_date" is in "DD.MM.YYYY" format.
        """
        today = datetime.today().date()
        upcoming_birthdays = []
        users = self.data.values()

        for user in users:
            if user.birthday is None:
                continue

            # Parse the birthday and set the year to the current year
            birthday = user.birthday.date().replace(year=today.year)

            date_subtraction = birthday - today
            # Skip iteration if the birthday is not within  the next 7 days
            if date_subtraction.days > 7 or date_subtraction.days < 0:
                continue

            # If birthday weekday is Saterday or Sunday - move the birthday to the next Monday
            if birthday.weekday() > 4:
                birthday += timedelta(days=7 - birthday.weekday())

            upcoming_birthdays.append(
                {
                    "name": user.name,
                    "congratulation_date": birthday.strftime("%d.%m.%Y"),
                }
            )

        return upcoming_birthdays
