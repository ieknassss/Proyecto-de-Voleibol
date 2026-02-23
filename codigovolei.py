from rich.console import Console
from rich.table import Table

console = Console()

tabla_de_jugadores = Table(title="Posiciones del Voleibol")

tabla_de_jugadores.add_column("Posición", style="cyan")
tabla_de_jugadores.add_column("Función", style="magenta")

tabla_de_jugadores.add_row("Armador", "Organiza el juego ofensivo del equipo")
tabla_de_jugadores.add_row("Opuesto", "Principal atacante del equipo")
tabla_de_jugadores.add_row("Líbero", "Especialista en defensa y recepción")
tabla_de_jugadores.add_row("Central", "Bloqueo y ataque rápido")
tabla_de_jugadores.add_row("Punta", "Ataque y apoyo en recepción")

console.print(tabla_de_jugadores)
