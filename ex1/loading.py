import importlib
import sys


def load_module(name: str):
    try:
        module = importlib.import_module(name)
    except ImportError:
        module = None
    return module


def check_dependencies(REQUIRED: list, OPTIONAL: list):
    loaded = {}
    missing_required = []
    missing_optional = []
    PACKAGE_PURPOSE = {
        "pandas": "Data manipulation ready",
        "numpy": "Numerical computation ready",
        "matplotlib": "Visualization ready",
        "requests": "Network access ready"}

    print("Checking dependencies:")

    for name in REQUIRED:
        module = load_module(name)
        if module is None:
            missing_required.append(name)
            print(f"[MISSING] {name} - Required dependency not available")
        else:
            loaded[name] = module
            print(f"[OK] {name} ({getattr(module, "__version__")})"
                  f" - {PACKAGE_PURPOSE[name]}")

    for name in OPTIONAL:
        module = load_module(name)
        if module is None:
            missing_optional.append(name)
            print(f"[OPTIONAL] {name} - Not installed (feature disabled)")
        else:
            loaded[name] = module
            print(f"[OK] {name} ({getattr(module, "__version__")})"
                  f" - {PACKAGE_PURPOSE[name]}")

    return loaded, missing_required, missing_optional


def run_analysis(loaded):
    np = loaded["numpy"]
    pd = loaded["pandas"]
    plt = importlib.import_module("matplotlib.pyplot")

    print("\nAnalyzing Matrix data...")

    points = 1000
    rng = np.random.default_rng(42)
    ticks = np.arange(points)
    signal = np.sin(ticks / 25) + rng.normal(0, 0.25, points)

    df = pd.DataFrame({
        "tick": ticks,
        "signal_strength": signal
    })

    print(f"Processing {len(df)} data points...")
    print("Generating visualization...")

    plt.figure(figsize=(10, 5))
    plt.plot(df["tick"], df["signal_strength"], label="Signal strength")
    plt.title("Matrix Signal Analysis")
    plt.xlabel("Tick")
    plt.ylabel("Signal")
    plt.legend()
    plt.tight_layout()

    output_file = "matrix_analysis.png"
    plt.savefig(output_file, dpi=140)

    print("\nAnalysis complete!")
    print(f"Results saved to: {output_file}")


if __name__ == "__main__":

    # Declared the required and optional packages
    REQUIRED = ["numpy", "pandas", "matplotlib"]
    OPTIONAL = ["requests"]

    print("LOADING STATUS: Loading programs...\n")

    loaded, missing_required, missing_optional = check_dependencies(REQUIRED,
                                                                    OPTIONAL)

    if missing_required:
        print("\nMissing required packages:")
        print(", ".join(missing_required))
        print("\nCannot continue without required dependencies.\n")
        print("Install with pip:")
        print("  pip install -r requirements.txt")
        print("\nInstall with Poetry:")
        print("  poetry install")
        print("  poetry run python loading.py")
        sys.exit(1)

    # All required dependencies are validated
    else:
        print("")
        run_analysis(loaded)

    if missing_optional:
        print("\nOptional packages missing:")
        print(", ".join(missing_optional))
        print("Continuing without optional features...")
