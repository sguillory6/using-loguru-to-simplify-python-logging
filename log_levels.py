>>> from loguru import logger
>>> logger.trace("This is a detailed trace message!")
>>> logger.debug("Debug message!")
2026-02-11 21:02:27.688 | DEBUG    | __main__:<module>:1 - Debug message!
>>> import sys
>>> logger.add(sys.stderr, level="TRACE")
1
>>> logger.trace("This will be visible")
2026-02-11 21:03:03.641 | TRACE    | __main__:<module>:1 - This will be visible
>>> logger.debug("A debug message")
2026-02-11 21:03:10.027 | DEBUG    | __main__:<module>:1 - A debug message
2026-02-11 21:03:10.027 | DEBUG    | __main__:<module>:1 - A debug message
>>> logger.remove()
>>> logger.add(sys.stderr, level="TRACE")
2
>>> logger.trace("This WILL be visible")
2026-02-11 21:03:46.954 | TRACE    | __main__:<module>:1 - This WILL be visible
>>> logger.debug("Now this appears exactly once")
2026-02-11 21:03:51.110 | DEBUG    | __main__:<module>:1 - Now this appears exactly once
>>> logger.info("As does this info message")
2026-02-11 21:03:55.061 | INFO     | __main__:<module>:1 - As does this info message