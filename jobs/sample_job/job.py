import os
import sys

import pandas as pd

from etl_framework import ExitCode, get_logger

log = get_logger("sample_job")


def main() -> int:
    env = os.getenv("ENV")
    if not env:
        log.error("ENV is not set")
        return ExitCode.CONFIG_ERROR
    log.info("Job started in %s (pandas %s)", env, pd.__version__)
    log.info("Job finished OK")
    return ExitCode.OK


if __name__ == "__main__":
    sys.exit(int(main()))