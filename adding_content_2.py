>>> import sys
>>> from loguru import logger
>>> logger.remove()
>>> logger.add(sys.stderr, format="{time} | {level} | {message} | {extra}")
1
>>> with logger.contextualize(request_id="abc789"):
...     logger.info("Processing request")
...     logger.info("Request completed")
...
2026-02-12T00:13:22.322119-0300 | INFO | Processing request | {'request_id': 'abc789'}
2026-02-12T00:13:22.322476-0300 | INFO | Request completed | {'request_id': 'abc789'}
>>> logger.info("Request is processed, this will not show extra context")
2026-02-12T00:13:28.309904-0300 | INFO | Request is processed, this will not show extra context | {}