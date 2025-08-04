import marimo

__generated_with = "0.14.16"
app = marimo.App(
    width="medium",
    layout_file="layouts/differential_evolution.grid.json",
)


@app.cell(hide_code=True)
def _():
    import marimo as mo

    return (mo,)


@app.cell(hide_code=True)
def _():
    from bioinspy.ed_p import (
        MAX_RANGE,
        MIN_RANGE,
        DEFAULT_SEED,
        diff_evol,
        create_population,
        print_info,
        evaluate_set,
        print_optimal_point,
    )

    return (
        DEFAULT_SEED,
        MAX_RANGE,
        MIN_RANGE,
        create_population,
        diff_evol,
        evaluate_set,
        print_info,
        print_optimal_point,
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        r"""
    # Evolución diferencial

    Este notebook sirve como interfaz para probar mi implementación del algoritmo de _Evolución Diferencial:_ `ed_p.py` que incluye las variantes: 

    - ED/rand/bin/p
    - ED/rand/exp/p
    - ED/best/bin/p
    - ED/best/exp/p
    """
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""**Nota:** En este tipo de cuaderno _(marimo)_ parece ser que los valores decimales tienen el separador de coma, mientras que el separador de miles es el punto. Verificar al momento de ingresar valores.""")
    return


@app.cell(hide_code=True)
def _(DEFAULT_SEED, mo):
    dropdown_variant = mo.ui.dropdown(
        options=["ED/rand/bin/p", "ED/rand/exp/p", "ED/best/bin/p", "ED/best/exp/p"],
        label="Variante",
        value="ED/rand/bin/p",
    )
    slider_dimension = mo.ui.slider(
        start=1, stop=5, label="Número de variables", value=2
    )
    slider_population_size = mo.ui.slider(
        start=1, stop=100, label="Tamaño de la población", value=5
    )
    slider_gens = mo.ui.slider(
        start=1, stop=100, label="Número de generaciones", value=5
    )
    slider_scaling_factor = mo.ui.slider(
        start=0.01, stop=1, step=0.01, label="Factor de escala", value=0.7
    )
    number_crossover_rate = mo.ui.number(
        start=0.00001, step=0.00001, label="Porcentaje de cruza", value=0.0001
    )
    number_differences = mo.ui.number(start=1, label="Number of differences", value=1)
    number_seed = mo.ui.number(
        start=1, label="Semilla de inicialización", value=DEFAULT_SEED
    )

    form = mo.md(f"""
        ## **Parámetros para el algoritmo.**

        {dropdown_variant}

        {slider_dimension}

        {slider_population_size}

        {slider_gens}

        {slider_scaling_factor}

        {number_crossover_rate}

        {number_differences}

        {number_seed}
    """)

    form
    return (
        dropdown_variant,
        number_crossover_rate,
        number_differences,
        number_seed,
        slider_dimension,
        slider_gens,
        slider_population_size,
        slider_scaling_factor,
    )


@app.cell(hide_code=True)
def _(MAX_RANGE, MIN_RANGE, mo, slider_dimension):
    form2 = None
    num_vars = slider_dimension.value
    if num_vars:
        sliders_coefficients = mo.ui.array(
            [
                mo.ui.number(label=rf"Coeficiente $a_{{{i}}}$: ", value=1, step=0.1)
                for i in range(num_vars)
            ]
        )
        sliders_exponents = mo.ui.array(
            [
                mo.ui.number(label=rf"Exponente $n_{{{i}}}$: ", value=2, start=1)
                for i in range(num_vars)
            ]
        )
        range_sliders_variables = mo.ui.array(
            [
                mo.ui.range_slider(
                    start=MIN_RANGE,
                    stop=MAX_RANGE,
                    step=1,
                    label=rf"Rango de la variable $x_{{{i}}}$: ",
                    value=[-5, 5],
                    show_value=True,
                )
                for i in range(num_vars)
            ]
        )

        _output = mo.md(f"""
                ## **Parámetros de la función objetivo y sus variables.**

                {sliders_coefficients}

                {sliders_exponents}

                {range_sliders_variables}
                """)

        form2 = mo.md(f"{_output}")

    form2
    return (
        num_vars,
        range_sliders_variables,
        sliders_coefficients,
        sliders_exponents,
    )


@app.cell(hide_code=True)
def _(
    dropdown_variant,
    mo,
    num_vars,
    number_crossover_rate,
    number_differences,
    number_seed,
    range_sliders_variables,
    slider_dimension,
    slider_gens,
    slider_population_size,
    slider_scaling_factor,
    sliders_coefficients,
    sliders_exponents,
):
    variant_opt = dropdown_variant.value.split("/")

    VARIANT = variant_opt[1]
    CROSSOVER = variant_opt[2]

    DIMENSION = slider_dimension.value
    MAX_GEN = slider_gens.value
    POPULATION_SIZE = slider_population_size.value
    SCALING_FACTOR = slider_scaling_factor.value
    CROSSOVER_RATE = number_crossover_rate.value
    DIFFERENCES = number_differences.value
    SEED = number_seed.value

    COEFFICIENTS = [a for a in sliders_coefficients.value]
    EXPONENTS = [n for n in sliders_exponents.value]
    INDEXES = [i for i in range(num_vars)]

    LIMITS = {i: l for i, l in zip(INDEXES, (range_sliders_variables.value))}

    objective_function = ""
    term = "$"
    for a, i, n in zip(COEFFICIENTS, INDEXES, EXPONENTS):
        if a != 1:
            term = term + rf"{a}\,x_{i}"
        else:
            term = term + f"x_{i}"
        if n != 1:
            term = term + f"^{n}"
        if i == len(INDEXES) - 1:
            break
        term = term + " + "

    objective_function = term + "$"

    objective_function_ui = mo.md(f"### Función objetivo: \n {objective_function}")

    objective_function_ui
    return (
        COEFFICIENTS,
        CROSSOVER,
        CROSSOVER_RATE,
        DIFFERENCES,
        DIMENSION,
        EXPONENTS,
        LIMITS,
        MAX_GEN,
        POPULATION_SIZE,
        SCALING_FACTOR,
        SEED,
        VARIANT,
    )


@app.cell(hide_code=True)
def _(
    COEFFICIENTS,
    CROSSOVER,
    CROSSOVER_RATE,
    DIFFERENCES,
    DIMENSION,
    EXPONENTS,
    LIMITS,
    MAX_GEN,
    POPULATION_SIZE,
    SCALING_FACTOR,
    SEED,
    VARIANT,
    create_population,
    diff_evol,
    evaluate_set,
    mo,
    print_info,
    print_optimal_point,
):
    initial_population_ui = None
    if DIFFERENCES < 1 or DIFFERENCES >= (POPULATION_SIZE - 1) // 2:
        initial_population_ui = mo.md(
            f"**El número de diferencias indicado no está permitido, éste puede ser hasta: {((POPULATION_SIZE - 1) // 2) - 1}**"
        )
    else:
        initial_population = create_population(
            population_size=POPULATION_SIZE,
            dimension=DIMENSION,
            limits=LIMITS,
            seed=SEED,
        )

        evaluation = evaluate_set(initial_population, COEFFICIENTS, EXPONENTS)
        initial_info = []
        print_info(initial_population, evaluation, initial_info)

        info_to_render = "\n\n".join(
            [
                f"${(row.split(', \t '))[0].replace(' ', '&nbsp;')}$, &emsp; ${(row.split(', \t '))[1]}$"
                for row in initial_info
            ]
        )

        population = diff_evol(
            crossover=CROSSOVER,
            variant=VARIANT,
            initial_population=initial_population,
            population_size=POPULATION_SIZE,
            dimension=DIMENSION,
            constants=COEFFICIENTS,
            exponents=EXPONENTS,
            number_of_differences=DIFFERENCES,
            max_gen=MAX_GEN,
            crossover_rate=CROSSOVER_RATE,
            scaling_factor=SCALING_FACTOR,
            seed=SEED,
        )

        optimal_point_str = print_optimal_point(
            population_size=POPULATION_SIZE,
            max_gen=MAX_GEN,
            constants=COEFFICIENTS,
            exponents=EXPONENTS,
            population=population,
            crossover=CROSSOVER,
            variant=VARIANT,
        )

        initial_population_ui = mo.md(
            f"""### La población inicial es:

    {info_to_render}

    """
        )

    initial_population_ui
    return (optimal_point_str,)


@app.cell
def _(mo, optimal_point_str):
    optimal_point_ui = mo.md(
        f"""
    ### **El punto mínimo encontrado es:**

    ### ${(optimal_point_str.replace(" ", "&emsp;").split("f"))[0]}$ \n
    ### $f{(optimal_point_str.replace(" ", "&emsp;").split("f"))[1]}$
        """
    ) # Not the fanciest solution, I have to admit, but it works for now
    optimal_point_ui
    return


if __name__ == "__main__":
    app.run()
