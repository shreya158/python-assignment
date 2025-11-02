from typing import List, Set

class Cinema:
    def __init__(self, total_seats: int, booked_seats: List[int] = None):
        self.total_seats = total_seats
        self.booked: Set[int] = set(booked_seats or [])

    def available_seats(self) -> List[int]:
        return [s for s in range(1, self.total_seats + 1) if s not in self.booked]

    def book_seat(self, seat: int) -> str:
        if seat < 1 or seat > self.total_seats:
            return f"Seat {seat} is invalid"
        if seat in self.booked:
            return f"Seat {seat} is already booked"
        self.booked.add(seat)
        return f"Seat {seat} booked successfully"

    def cancel_seat(self, seat: int) -> str:
        if seat in self.booked:
            self.booked.remove(seat)
            return f"Seat {seat} cancelled"
        return f"Seat {seat} is not booked"

if __name__ == "__main__":
    total_seats = 10
    booked_seats = [2, 5, 7]
    book_seat_num = 3
    cancel_seat_num = 5

    cinema = Cinema(total_seats, booked_seats)
    print(cinema.book_seat(book_seat_num))   # Book seat 3
    print(cinema.cancel_seat(cancel_seat_num))  # Cancel seat 5
    print("Available seats:", cinema.available_seats())
    
