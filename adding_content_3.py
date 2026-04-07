>>> import sys
>>> from loguru import logger
>>> logger.remove()
>>> logger.add(sys.stderr, format="{time} | {level} | {message} | {extra}")
1
>>> user_logger = logger.bind(user_id=123)
>>> with user_logger.contextualize(request_id="abc789"):
...     user_logger.info("Processing user request")
...
2026-02-12T00:17:43.034490-0300 | INFO | Processing user request | {'request_id': 'abc789', 'user_id': 123}
>>> user_logger.info("Another user action unrelated to previous request")
2026-02-12T00:17:49.463104-0300 | INFO | Another user action unrelated to previous request | {'user_id': 123}