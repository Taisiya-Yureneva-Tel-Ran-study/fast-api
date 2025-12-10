import logging

logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s - [%(levelname)s]   %(name)s - %(message)s",
)

logger = logging.getLogger("my_app")