### Logging Your Code ###

import logging

# info = dir(logging)
# print(info)

logging.basicConfig(filename="Errors.log",
                    filemode="a",
                    format="(%(asctime)s) | %(name)s | %(levelname)s => '%(message)s'",
                    datefmt="%d/%b/%Y ; %H:%M:%S")

logger = logging.getLogger("olid")

logger.error("This is Error message!")

