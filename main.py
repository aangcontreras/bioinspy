from bioinspy import ed_p as de


def main():
    MAX_GEN = 5
    POPULATION_SIZE = 5
    SCALING_FACTOR = 0.7
    CROSSOVER_RATE = 0.0001
    DIMENSION = 2
    CONSTANTS = [1, 1]
    EXPONENTS = [2, 2]
    NUMBER_OF_DIFFERENCES = 1

    initial_population = de.create_population(
        POPULATION_SIZE, DIMENSION, {0: [-5, 5], 1: [-5, 5]}, de.DEFAULT_SEED
    )

    de.diff_evol(
        "bin",
        "best",
        initial_population,
        POPULATION_SIZE,
        DIMENSION,
        CONSTANTS,
        EXPONENTS,
        NUMBER_OF_DIFFERENCES,
        MAX_GEN,
        CROSSOVER_RATE,
        SCALING_FACTOR,
        de.DEFAULT_SEED,
    )


if __name__ == "__main__":
    main()
