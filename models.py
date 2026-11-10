import enum
from datetime import datetime

from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import CheckConstraint, ForeignKey, String, Text
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass


db = SQLAlchemy(model_class=Base)


class UserRole(enum.Enum):
    customer = 1
    management_staff = 2


class User(db.Model):
    __tablename__ = 'user'

    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(255), unique=True)
    password: Mapped[str] = mapped_column(String(255))  # Store password hashes, not plaintext passwords.
    role: Mapped[UserRole]


class Movie(db.Model):
    __tablename__ = 'movie'

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(255))
    synopsis: Mapped[str] = mapped_column(Text)
    duration: Mapped[int]  # Minutes
    age_rating: Mapped[str] = mapped_column(String(20))
    metadata_info: Mapped[str] = mapped_column(Text)
    director: Mapped[str] = mapped_column(String(255))
    casting: Mapped[str] = mapped_column(Text)
    genre: Mapped[str] = mapped_column(String(150))
    poster: Mapped[str] = mapped_column(String(500))  # Image path


class Screen(db.Model):
    __tablename__ = 'screen'

    id: Mapped[int] = mapped_column(primary_key=True)
    identifier: Mapped[str] = mapped_column(String(50), unique=True)
    capacity: Mapped[int]


class FoodBeverage(db.Model):
    __tablename__ = 'food_beverage'

    __table_args__ = (
        CheckConstraint('price >= 0', name='ck_food_beverage_price_nonnegative'),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(120))
    description: Mapped[str] = mapped_column(Text)
    price: Mapped[float]
    is_package: Mapped[bool] = mapped_column(default=False)


class Showtime(db.Model):
    __tablename__ = 'showtime'

    id: Mapped[int] = mapped_column(primary_key=True)
    date_time: Mapped[datetime]

    movie_id: Mapped[int] = mapped_column(ForeignKey('movie.id'))
    screen_id: Mapped[int] = mapped_column(ForeignKey('screen.id'))

    movie: Mapped['Movie'] = relationship()
    screen: Mapped['Screen'] = relationship()


class TicketPrice(db.Model):
    __tablename__ = 'ticket_price'

    id: Mapped[int] = mapped_column(primary_key=True)
    day_of_week: Mapped[str] = mapped_column(String(15), unique=True)
    price: Mapped[float]


class Booking(db.Model):
    __tablename__ = 'booking'

    id: Mapped[int] = mapped_column(primary_key=True)
    number_of_seats: Mapped[int]
    total_price: Mapped[float]
    booking_time: Mapped[datetime] = mapped_column(default=datetime.utcnow)

    user_id: Mapped[int] = mapped_column(ForeignKey('user.id'))
    showtime_id: Mapped[int] = mapped_column(ForeignKey('showtime.id'))

    user: Mapped['User'] = relationship()
    showtime: Mapped['Showtime'] = relationship()


class BookingFoodItem(db.Model):
    __tablename__ = 'booking_food_item'

    id: Mapped[int] = mapped_column(primary_key=True)
    quantity: Mapped[int]
    line_price: Mapped[float]

    booking_id: Mapped[int] = mapped_column(ForeignKey('booking.id'))
    food_beverage_id: Mapped[int] = mapped_column(ForeignKey('food_beverage.id'))

    booking: Mapped['Booking'] = relationship()
    food_beverage: Mapped['FoodBeverage'] = relationship()
