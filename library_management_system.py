import asyncio
from typing import Dict, List

# In-memory database
books: Dict[int, str] = {1: "Python Basics", 2: "OOP Concepts"}
borrowed: Dict[int, List[int]] = {}  # user_id -> list of book_ids

async def borrow_book(user_id: int, book_id: int) -> str:
    await asyncio.sleep(1)  # simulate delay
    borrowed.setdefault(user_id, []).append(book_id)
    return f"User {user_id} borrowed {books[book_id]}"

async def return_book(user_id: int, book_id: int) -> str:
    await asyncio.sleep(1)  # simulate delay
    if book_id in borrowed.get(user_id, []):
        borrowed[user_id].remove(book_id)
        return f"User {user_id} returned {books[book_id]}"
    return f"Book not found in user {user_id}'s borrowed list"

async def main():
    tasks = [
        borrow_book(101, 1),
        borrow_book(102, 2),
        return_book(101, 1),
        borrow_book(103, 1)
    ]
    results = await asyncio.gather(*tasks)
    for r in results:
        print(r)

if __name__ == "__main__":
    asyncio.run(main())