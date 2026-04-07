>>> from loguru import logger
>>> logger
<loguru.logger handlers=[(id=0, level=10, sink=<stderr>)]>
>>> logger.add("app.log")
1
>>> logger
<loguru.logger handlers=[(id=0, level=10, sink=<stderr>), (id=1, level=10, sink='app.log')]>
>>> logger.info("This message goes to app.log")
2026-02-12 00:32:18.508 | INFO     | __main__:<module>:1 - This message goes to app.log
