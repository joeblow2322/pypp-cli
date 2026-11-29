import subprocess
from util_scripts.calling_cli.util import calc_test_dir_python_executable

if __name__ == "__main__":
    libs = [
        # r"C:\Users\user\PycharmProjects\bridge-library-test-0",
        # r"C:\Users\user\PycharmProjects\bridge-library-test-1",
        # r"C:\Users\user\PycharmProjects\pure-library-test-0",
        r"C:\Users\user\PycharmProjects\bridge-lib-glfw",
        r"C:\Users\user\PycharmProjects\bridge-lib-opengl",
        # r"C:\Users\user\PycharmProjects\pypp-python",
    ]
    subprocess.check_call(
        [
            calc_test_dir_python_executable(),
            "-m",
            "pip",
            "install",
            *libs,
        ]
    )
