>>> import sys
>>> from loguru import logger
>>> logger.remove()
>>> logger.add(sys.stderr, format="{time} | {level} | {message} | {extra}")
1
>>> logger.info("User logged in", user_id=123)
2026-02-11T23:52:45.405576-0300 | INFO | User logged in | {'user_id': 123}
>>> logger.info("User logged in")
2026-02-12T00:03:23.479576-0300 | INFO | User logged in | {}
>>> user_logger = logger.bind(user_id=123)
>>> user_logger.info("User logged in")
2026-02-12T00:09:36.786550-0300 | INFO | User logged in | {'user_id': 123}
>>> user_logger.info("User started a session")
2026-02-12T00:09:42.033675-0300 | INFO | User started a session | {'user_id': 123}