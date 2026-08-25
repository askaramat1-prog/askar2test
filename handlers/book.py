from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext

from db.main_db import add_book, get_books_from_db


router = Router()

class BookForm(StatesGroup):
    book_id = State()
    name = State()
    author = State()
    genre = State()


@router.message(Command("add_book"))
async def add_book_start(message: Message, state: FSMContext):
    await state.set_state(BookForm.book_id)

    await message.answer("Введите номер книги:")


@router.message(BookForm.book_id)
async def get_book_id(message: Message, state: FSMContext):
    if not message.text.isdigit():
        await message.answer("Номер книги должен быть числом. Попробуйте ещё раз:")
        return

    await state.update_data(book_id=int(message.text))
    await state.set_state(BookForm.name)

    await message.answer("Введите название книги:")


@router.message(BookForm.name)
async def get_name(message: Message, state: FSMContext):
    await state.update_data(name=message.text)
    await state.set_state(BookForm.author)

    await message.answer("Введите автора книги:")
@router.message(BookForm.author)
async def get_author(message: Message, state: FSMContext):
    await state.update_data(author=message.text)
    await state.set_state(BookForm.genre)

    await message.answer("Введите жанр книги:")


@router.message(BookForm.genre)
async def get_genre(message: Message, state: FSMContext):
    await state.update_data(genre=message.text)

    data = await state.get_data()

    await add_book(
        book_id=data["book_id"],
        name=data["name"],
        author=data["author"],
        genre=data["genre"]
    )

    await message.answer(
        f"Книга добавлена!\n\n"
        f"Номер: {data['book_id']}\n"
        f"Название: {data['name']}\n"
        f"Автор: {data['author']}\n"
        f"Жанр: {data['genre']}"
    )
    await state.clear()

@router.message(Command("books"))
async def get_books(message: Message):
    books = await get_books_from_db()
    if not books:
        await message.answer("Каталог книг пуст.")
        return

    for book in books:
        book_id, name, author, genre = book

        await message.answer(
            f"Номер: {book_id}\n"
            f"Название: {name}\n"
            f"Автор: {author}\n"
            f"Жанр: {genre}"
        )