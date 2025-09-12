from loguru import logger
import os


def setup_logging(output_dir: str) -> None:
    os.makedirs(output_dir, exist_ok=True)
    logger.remove()
    logger.add(os.path.join(output_dir, "run.log"), rotation="1 MB", level="INFO")
