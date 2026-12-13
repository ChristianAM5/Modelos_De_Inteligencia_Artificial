def saludar(nombre: str) -> str:
    return f"¡Hola, {nombre}!"


def main() -> None:
    nombre = input("¿Cómo te llamas? ").strip() or "mundo"
    mensaje = saludar(nombre)
    print(mensaje)


if __name__ == "__main__":
    main()
