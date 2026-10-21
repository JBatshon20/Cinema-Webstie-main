import enum
from datetime import datetime
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey
from sqlalchemy import CheckConstraint


db = SQLAlchemy()

# Déclaration du type énuméré pour les rôles
class UserRole(enum.Enum):
    customer = 1
    management_staff = 2

class User(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(unique=True)
    password: Mapped[str] # À stocker salé et chiffré
    role: Mapped["UserRole"]

class Movie(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str]
    synopsis: Mapped[str]
    duration: Mapped[int] # en minutes
    age_rating: Mapped[str]
    metadata_info: Mapped[str] 
    director: Mapped[str]
    casting: Mapped[str]
    genre: Mapped[str] 
    poster: Mapped[str] # chemin vers l'image

class Screen(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    identifier: Mapped[str] = mapped_column(unique=True) # numéro ou nom
    capacity: Mapped[int]

class FoodBeverage(db.Model):
    __table_args__ = (
        CheckConstraint("price >= 0", name="ck_food_beverage_price_nonnegative"),
    )
    
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    description: Mapped[str]
    price: Mapped[float]
    is_package: Mapped[bool] = mapped_column(default=False)

class Showtime(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    date_time: Mapped[datetime]
    
    movie_id: Mapped[int] = mapped_column(ForeignKey("movie.id"))
    screen_id: Mapped[int] = mapped_column(ForeignKey("screen.id"))
    
    movie: Mapped["Movie"] = relationship()
    screen: Mapped["Screen"] = relationship()

class TicketPrice(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    day_of_week: Mapped[str] = mapped_column(unique=True) # ex: 'Monday'
    price: Mapped[float]

class Booking(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    number_of_seats: Mapped[int]
    total_price: Mapped[float]
    booking_time: Mapped[datetime] = mapped_column(default=datetime.utcnow)
    
    user_id: Mapped[int] = mapped_column(ForeignKey("user.id"))
    showtime_id: Mapped[int] = mapped_column(ForeignKey("showtime.id"))
    
    user: Mapped["User"] = relationship()
    showtime: Mapped["Showtime"] = relationship()

class BookingFoodItem(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    quantity: Mapped[int]
    line_price: Mapped[float]
    
    booking_id: Mapped[int] = mapped_column(ForeignKey("booking.id"))
    food_beverage_id: Mapped[int] = mapped_column(ForeignKey("food_beverage.id"))
    
    booking: Mapped["Booking"] = relationship()
    food_beverage: Mapped["FoodBeverage"] = relationship()