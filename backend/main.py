
from cli import run_cli
from error_logger import log_error


if __name__ == "__main__":
    try:
        run_cli()
    except Exception as error:
        log_error(error)
        print(f"Application error: {error}")
