# 🦜 Bioinspy: (Algoritmos Bio-Inspirados)

En este repositorio se encuentran mis implementaciones de algunos Algoritmos de Cómputo Bio-inspirado. Se irán añadiendo más en el futuro.
El contenido de este repositorio es con fines educativos propios.

Algoritmos Implementados:

- Evolución diferencial:
  - Con variante de selección:
    - Aleatoria^[Es decir, se escoge aleatoriamente al vector base de entre los restantes de la población]
    - _Por aptitud_^[Se refiere a que se toma al mejor individuo en cada generación como vector base.]
  - Con recombinación:
    - Exponencial
    - Binomial

- Optimización por Cúmulos de Partículas (Particle Swarm Optimization [PSO])

Los ejemplos prácticos pueden consultarse desde la web en este enlace:

## Instalación

En caso de querer descargar el repositorio y ejecutarlo en local, se debe seguir lo descrito a continuación:

**Nota: Para usuarios de Windows se recomienda usar Powershell, Git Bash o WSL, según con lo que se esté más familiarizado**

1. Descargar o clonar el repositorio

```sh
git clone https://github.com/aangcontreras/bioinspy.git
cd bioinspy
```

2. Tener instalado o instalar el gestor de paquetes de Python [`uv`](https://github.com/astral-sh/uv): y ejecutar

```sh
uv sync
```

3. Ejecutar `marimo` con el comando

```sh
uv run marimo run notebooks/<nombre-del-notebook>
```

Opcionalmente, se puede ejecutar el archivo `main.py` por separado que viene con un ejemplo de cada algoritmo con parámetros por defecto.

```sh
uv run main.py
```