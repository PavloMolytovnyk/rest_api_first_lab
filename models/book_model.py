from enum import Enum


class BookStatus(str, Enum):
    available = "available"
    borrowed = "borrowed"