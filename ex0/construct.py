import sys
import os
import site

# sys.prefix = Actual prefix of the path to install content??
# sys.prefix = Prefix of the predetermined path to install content??


def in_venv() -> bool:
    return sys.prefix != sys.base_prefix


def show_outside_matrix() -> None:
    if in_venv():
        print("MATRIX STATUS: Welcome to the construct")

        print(f"\nCurrent Python: {sys.executable}")
        print(f"Virtual Environment: {os.path.basename(sys.prefix)}")
        print(f"Environment Path: {sys.prefix}")

        print("\nSUCCESS: You're in an isolated environment!")
        print("Safe to install packages without affecting\nthe global system.")

        print(f"\nPackage installation path:\n{site.getsitepackages()}")

    else:
        print("MATRIX STATUS: You're still plugged in")

        print(f"\nCurrent Python: {sys.executable}")
        print(f"Virtual Environment: None detected")

        print("\nWARNING: You're in the global environment!")
        print("The machines can see everything you install.")

        print("To enter the construct, run:")
        print("python -m venv matrix_env")
        print("source matrix_env/bin/activate # On Unix")
        print("matrix_env\\Scripts\\activate # On Windows")
        print("\nThen run this program again.")


if __name__ == "__main__":
    show_outside_matrix()
