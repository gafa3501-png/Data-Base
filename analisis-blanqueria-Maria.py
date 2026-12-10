import matplotlib.pyplot as plt
from sqlalchemy import MetaData, Table, create_engine, func, select
from sqlalchemy.orm import Session

DATABASE_URL = (
    "mysql+pymysql://blanqueriaMaria:bm123456@10.9.120.5:3306/Blanqueria-Maria"
)

engine = create_engine(DATABASE_URL)
metadata = MetaData()

clientes = Table("clientes", metadata, autoload_with=engine)
ventas = Table("ventas", metadata, autoload_with=engine)


def main():
    consulta = (
        select(
            clientes.c.nombre,
            func.sum(ventas.c.total).label("total_comprado"),
        )
        .join(ventas, clientes.c.id == ventas.c.cliente_id)
        .group_by(clientes.c.id, clientes.c.nombre)
        .order_by(func.sum(ventas.c.total).desc())
    )

    with Session(engine) as session:
        filas = session.execute(consulta).all()

    if not filas:
        print("No hay compras registradas.")
        return

    nombres = [fila.nombre for fila in filas]
    totales = [float(fila.total_comprado) for fila in filas]

    print(f"Cliente que más compró: {nombres[0]} (${totales[0]:,.2f})")

    plt.figure(figsize=(8, 6))
    plt.pie(
        totales,
        labels=nombres,
        autopct="%1.1f%%",
        startangle=90,
    )
    plt.title("Porcentaje comprado por cliente")
    plt.axis("equal")  # Mantiene el círculo parejo
    plt.tight_layout()
    plt.savefig("grafico_pastel_clientes.png")
    plt.show()


if __name__ == "__main__":
    main()
