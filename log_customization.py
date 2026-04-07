>>> import sys
>>> from loguru import logger
>>> logger.remove()
>>> logger.add(sys.stderr, format="{message}")
1
>>> logger.info("A minimal log message")
A minimal log message
>>> logger.remove()
>>> logger.add(sys.stderr, format="{time:YYYY-MM-DD HH:mm:ss} | {level} | {message}")
2
>>> logger.info("A more informative log message")
2026-02-11 22:08:58 | INFO | A more informative log message
>>> logger.remove()
>>> logger.add(sys.stderr, format="[{time:HH:mm:ss}] >> {name}:{line} >> {level}: {message}")
3
>>> logger.warning("Primary database unavailable, using replica")
[22:09:34] >> __main__:1 >> WARNING: Primary database unavailable, using replica