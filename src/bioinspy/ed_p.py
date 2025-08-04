from functools import reduce
from typing import Literal

import numpy as np

MAX_RANGE = 1e2
MIN_RANGE = -1e2
# DEFAULT_SEED = 22827099547717202245
# DEFAULT_SEED = 228270995477172022  # Notably better optimal point with exp crossover
DEFAULT_SEED = 2282709954771  # Same optimal point with both crossovers

Crossover = Literal["bin", "exp"]
Variant = Literal["rand", "best"]


def diff_evol(
    crossover: Crossover,
    variant: Variant,
    initial_population: dict[tuple, np.ndarray],
    population_size: int,
    dimension: int,
    constants: list,
    exponents: list,
    number_of_differences: int,
    max_gen: int,
    crossover_rate: float,
    scaling_factor: float,
    seed: int,
) -> dict[tuple, np.ndarray]:
    rng = np.random.default_rng(seed=seed)
    population = initial_population
    evaluation = evaluate_set(initial_population, constants, exponents)
    print_info(initial_population, evaluation)

    if number_of_differences < 1 or number_of_differences >= (population_size - 1) // 2:
        print(
            f"The given number of vector differences is not allowed, it has to be in the range:[1, {((population_size - 1) // 2) - 1}]"
        )

        return population

    for gen in range(1, max_gen + 1):
        children = {
            (n, gen): np.array(population[(n, gen - 1)], dtype=float)
            for n in range(population_size)
        }
        for i in range(population_size):
            r_indexes = {r for r in range(population_size)}
            r_indexes.discard(i)
            random_indexes = []
            for _ in range(2 * number_of_differences + 1):
                r = rng.choice(np.array(list(r_indexes)))
                random_indexes.append(int(r))
                r_indexes.discard(int(r))

            r_indexes = random_indexes

            if variant == "best":
                evaluation = evaluate_set(children, constants, exponents)

                base_vector_index = evaluation.argmin()

                r_indexes.remove(
                    base_vector_index
                ) if base_vector_index in r_indexes else r_indexes.pop()
            else:
                base_vector_index = r_indexes.pop()

            r_indexes = list(r_indexes)
            base_vector = population[(base_vector_index, gen - 1)]

            pairs_of_vectors = []

            for k in range(0, len(r_indexes), 2):
                pairs_of_vectors.append(
                    (
                        population[(r_indexes[k], gen - 1)],
                        population[(r_indexes[k + 1], gen - 1)],
                    )
                )

            j_rand = int(rng.integers(0, dimension))

            if crossover == "bin":
                # Crossover
                for j in range(dimension):
                    rand_num = rng.random()
                    if rand_num < crossover_rate or j == j_rand:
                        # "Inline" mutation or mutation "per coordinate"
                        mutation_j = 0

                        for p in pairs_of_vectors:
                            mutation_j = mutation_j + (p[0][j] - p[1][j])

                        children[(i, gen)][j] = base_vector[j] + scaling_factor * (
                            mutation_j
                        )
                    else:
                        children[(i, gen)][j] = population[(i, gen - 1)][j]

            elif crossover == "exp":
                # Crossover
                j = j_rand

                mutation_j = 0

                for p in pairs_of_vectors:
                    mutation_j += p[0][j] - p[1][j]

                children[(i, gen)][j] = base_vector[j] + scaling_factor * (mutation_j)
                rand_num = rng.random()
                while rand_num < crossover_rate:
                    j += 1
                    if j == dimension:
                        j = 0
                    elif j == j_rand:
                        break
                    # "Inline" mutation
                    mutation_j = 0

                    for p in pairs_of_vectors:
                        mutation_j += p[0][j] - p[1][j]

                    children[(i, gen)][j] = base_vector[j] + scaling_factor * (
                        mutation_j
                    )

            # Selection
            if objective_func(
                children[(i, gen)], constants, exponents
            ) < objective_func(population[(i, gen - 1)], constants, exponents):
                population[(i, gen)] = children[(i, gen)]
            else:
                population[(i, gen)] = population[(i, gen - 1)]

    print_optimal_point(
        population_size, max_gen, constants, exponents, population, crossover, variant
    )

    return population


def print_optimal_point(
    population_size: int,
    max_gen: int,
    constants: np.ndarray | list,
    exponents: np.ndarray | list,
    population: dict,
    crossover: Crossover,
    variant: Variant,
) -> str:
    min = objective_func(
        population[list(population.keys())[-population_size]], constants, exponents
    )

    min_idx = 0
    for idx, item in enumerate(list(population.items())[-population_size:-1]):
        if min > objective_func(item[1], constants, exponents):
            min = objective_func(item[1], constants, exponents)
            min_idx = idx
    optimal_point_str = f"x_{{({min_idx},{max_gen})}}={population[(min_idx, max_gen)]}, f(x_{{({min_idx},{max_gen})}})={min}"
    final_message = f"The optimal point is: \nx_({min_idx}, {max_gen})={population[(min_idx, max_gen)]}, f(x_({min_idx}, {max_gen}))={min} \nCrossover: \n{crossover}\nVariant: \n{variant}"
    print(final_message)
    return optimal_point_str


def base_func(x, c, e) -> float:
    return c * x**e


def objective_func(
    individual: np.ndarray | list,
    constants: np.ndarray | list,
    exponents: np.ndarray | list,
) -> float:
    individual = list(individual) if not (isinstance(individual, list)) else individual
    evaluation = reduce(
        lambda x, y: x + y,
        map(lambda i, c, e: base_func(i, c, e), individual, constants, exponents),
    )
    return evaluation


def create_population(
    population_size: int, dimension: int, limits: dict, seed: int
) -> dict[tuple, np.ndarray]:
    rng = np.random.default_rng(seed=seed)
    initial_population = {
        (i, 0): np.array(
            [
                rng.uniform(
                    low=limits[j][0] if j in limits.keys() else MIN_RANGE,
                    high=limits[j][1] if j in limits.keys() else MAX_RANGE,
                )
                for j in range(dimension)
            ]
        )
        for i in range(population_size)
    }

    return initial_population


def evaluate_set(
    population: dict, constants: np.ndarray | list, exponents: np.ndarray | list
) -> np.ndarray:
    evaluation = np.array(
        list(
            map(
                lambda i: objective_func(i, list(constants), list(exponents)),
                list(population.values()),
            )
        )
    )
    return evaluation


def print_info(population: dict, evaluation, info: list = []) -> list:
    for e, ind in enumerate(population.items()):
        row = f"x_{{{str(ind[0]).replace(' ', '')}}}={ind[1]}, \t f(x_{{{ind[0]}}})={evaluation[e]}"
        info.append(row)
        print(row)

    last_info = info
    return last_info
