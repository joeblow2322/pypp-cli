from pathlib import Path
from util_scripts.calling_cli.util import run_cli


if __name__ == "__main__":
    run_cli(
        ["delete_cpp"],
        Path(r"C:\Users\user\PycharmProjects\test_lib"),
    )
