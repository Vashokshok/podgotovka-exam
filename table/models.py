from sqlalchemy import Integer, String, ForeignKey, Column, Float
from sqlalchemy.orm import declarative_base, relationship


Base = declarative_base()

class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    email = Column(String, nullable=False, unique=True)

    user_id = relationship('Korzina', back_populates='korzinas')


class Korzina(Base):
    __tablename__ = 'korzines'

    id = Column(Integer, primary_key=True)
    name_tovar = Column(String, nullable=False)
    price = Column(Float, nullable=False)
    korziba_id = Column(Integer, ForeignKey('users.id', ondelete='CASCADE'), nullable=False)

    korzinas = relationship(User, back_populates='user_id')