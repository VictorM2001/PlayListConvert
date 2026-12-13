from pathlib import Path


def contar_archivos_mp3(ruta, incluir_subcarpetas=True):
	"""Contador de MP3, Devuelve la cantidad de archivos MP3 existentes en una ruta."""
	directorio = Path(ruta).expanduser()

	if not directorio.is_dir():
		raise NotADirectoryError(f"La ruta no existe o no es una carpeta: {directorio}")

	archivos = directorio.rglob("*") if incluir_subcarpetas else directorio.glob("*")
	return sum(1 for archivo in archivos if archivo.is_file() and archivo.suffix.lower() == ".mp3")


if __name__ == "__main__":
	ruta = input("Ingresa la ruta que quieres analizar: ").strip().strip('"')

	try:
		cantidad = contar_archivos_mp3(ruta)
		print(f"Se encontraron {cantidad} archivos MP3 en la ruta indicada y sus subcarpetas.")
	except NotADirectoryError as error:
		print(error)
