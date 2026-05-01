import importlib
import sys


def load_module(name: str) -> object | None:
    try:
        module = importlib.import_module(name)
    except ImportError:
        module = None
    return module


def check_dependencies(REQUIRED: list[str]) -> tuple[dict[str, object],
                                                     list[str]]:
    loaded = {}
    missing_required = []
    PACKAGE_PURPOSE = {
        "pandas": "Data manipulation ready",
        "numpy": "Numerical computation ready",
        "matplotlib": "Visualization ready",
    }

    print("Checking dependencies:")

    for name in REQUIRED:
        module = load_module(name)
        if module is None:
            missing_required.append(name)
            print(f"[MISSING] {name} - Required dependency not available")
        else:
            loaded[name] = module
            print(f"[OK] {name} ({getattr(module, '__version__')})"
                  f" - {PACKAGE_PURPOSE[name]}")

    return (loaded, missing_required)


def run_analysis(loaded: dict[str, object]) -> None:
    # Retrieve the modules that were successfully loaded
    #  during dependency checks
    np = loaded["numpy"]  # Creates data
    pd = loaded["pandas"]  # Organizes into tables

    # Import pyplot to create and save the chart
    plt = importlib.import_module("matplotlib.pyplot")

    print("\nAnalyzing Matrix data...")

    # NumPy generates 1000 points: 0, 1, 2, ..., 999
    points = 1000
    x = getattr(np, "arange")(points)

    # Build a very simple representation of an increasing line
    # y = x / 100  ->  0.00, 0.01, 0.02, ...
    y = x / 100

    # Pandas organizes the data into a table of two columns
    df = getattr(pd, "DataFrame")({"x": x, "y": y})
    print(f"Processing {len(df)} data points...")

    print("Generating visualization...")
    # Plot the x-y line
    getattr(plt, "plot")(df["x"], df["y"])

    # Save the result as a PNG file in the current directory
    getattr(plt, "savefig")("matrix_analysis.png")
    print("\nAnalysis complete!")
    print("Results saved to: matrix_analysis.png")


if __name__ == "__main__":

    # Declared the required and optional packages
    REQUIRED = ["numpy", "pandas", "matplotlib"]

    print("LOADING STATUS: Loading programs...\n")

    loaded, missing_required = check_dependencies(REQUIRED)

    if missing_required:
        print("\nMissing required packages:")
        print(", ".join(missing_required))
        print("\nCannot continue without required dependencies.\n")
        print("Install with pip:")
        # To test it, create a venv apart
        print("  pip install -r requirements.txt")
        print("\nInstall with Poetry:")
        print("  poetry install")
        # Automatically creates a separated venv with the declared packages
        print("  poetry run python loading.py")
        # Allows to execute the command inside the venv and exit
        #  automatically after using 'poetry run ...'
        sys.exit(1)

    # All required dependencies are validated
    else:
        print("")
        run_analysis(loaded)
