from sqlalchemy import (
    create_engine,
    Column,
    Integer,
    String,
    Numeric,
    Date,
    ForeignKey
)

from sqlalchemy.orm import declarative_base, relationship


# Cambiar la contraseña si el usuario root tiene una
DATABASE_URL = (
    "mysql+pymysql://blanqueriaMaria:bm123456@10.9.120.5:3306/Blanqueria-Maria"
)

engine = create_engine(
    DATABASE_URL,
    echo=True
)

Base = declarative_base()


class Producto(Base):
    __tablename__ = "productos"

    id = Column(Integer, primary_key=True, autoincrement=True)
    nombre = Column(String(100), nullable=False)
    categoria = Column(String(50), nullable=False)
    precio = Column(Numeric(10, 2), nullable=False)
    stock = Column(Integer, nullable=False)

    detalles = relationship(
        "DetalleVenta",
        back_populates="producto"
    )


class Cliente(Base):
    __tablename__ = "clientes"

    id = Column(Integer, primary_key=True, autoincrement=True)
    nombre = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    telefono = Column(String(30))

    ventas = relationship(
        "Venta",
        back_populates="cliente"
    )


class Venta(Base):
    __tablename__ = "ventas"

    id = Column(Integer, primary_key=True, autoincrement=True)
    fecha = Column(Date, nullable=False)
    cliente_id = Column(Integer, ForeignKey("clientes.id"), nullable=False)
    total = Column(Numeric(12, 2), nullable=False)

    cliente = relationship(
        "Cliente",
        back_populates="ventas"
    )

    detalles = relationship(
        "DetalleVenta",
        back_populates="venta"
    )


class DetalleVenta(Base):
    __tablename__ = "detalle_ventas"

    id = Column(Integer, primary_key=True, autoincrement=True)
    venta_id = Column(Integer, ForeignKey("ventas.id"), nullable=False)
    producto_id = Column(Integer, ForeignKey("productos.id"), nullable=False)
    cantidad = Column(Integer, nullable=False)
    precio_unitario = Column(Numeric(10, 2), nullable=False)

    venta = relationship(
        "Venta",
        back_populates="detalles"
    )

    producto = relationship(
        "Producto",
        back_populates="detalles"
    )


# Crear todas las tablas mediante ORM
Base.metadata.create_all(engine)

print("Tablas creadas correctamente mediante ORM.")