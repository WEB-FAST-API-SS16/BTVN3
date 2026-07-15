from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()

class Fleet(Base):
    __tablename__ = 'fleet'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    
    # Đồng bộ 2 chiều với Driver
    drivers = relationship("Driver", back_populates="fleet")

class Driver(Base):
    __tablename__ = 'driver'
    
    id = Column(Integer, primary_key=True)
    full_name = Column(String(100), nullable=False)
    status = Column(String(20))
    fleet_id = Column(Integer, ForeignKey('fleet.id'))
    
    # Đồng bộ 2 chiều với Fleet
    fleet = relationship("Fleet", back_populates="drivers")
    # Gọi thẳng danh sách cars thông qua bảng trung gian 'booking'
    cars = relationship("Car", secondary="booking", back_populates="drivers")

class Car(Base):
    __tablename__ = 'car'
    
    id = Column(Integer, primary_key=True)
    license_plate = Column(String(20), nullable=False)
    status = Column(String(20))
    
    # Đồng bộ ngược lại với Driver qua bảng trung gian
    drivers = relationship("Driver", secondary="booking", back_populates="cars")

class Booking(Base):
    __tablename__ = 'booking'
    
    id = Column(Integer, primary_key=True)
    driver_id = Column(Integer, ForeignKey('driver.id'))
    car_id = Column(Integer, ForeignKey('car.id'))