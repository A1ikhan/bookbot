import re

BOOK_PATH = 'book/book.txt'
PAGE_SIZE = 1050

book: dict[int, str] = {}


def _get_part_text(text: str, start: int, size: int) -> tuple[str, int]:
    if size > len(text):
        print(len(text))
        edit_text: str = re.sub(r'[,.:;!?]\.+S', "", text[start:start + size])
        edit_text: list[str] = re.findall(r'(?s).+[.,:;!?]', edit_text)
        return edit_text[0]
    else:
        return text


def prepare_book(path: str) -> None:
    with open(path, 'r', encoding='utf8') as txt:
        text = txt.read()

    count: int = 1
    while text:
        book[count] = _get_part_text(text, 0, PAGE_SIZE).lstrip('\n\t')
        text = text.partition(book[count])[-1]
        count += 1
