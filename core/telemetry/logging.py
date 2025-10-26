import logging
logger = logging.getLogger('nmvf')
if not logger.handlers:
    h = logging.StreamHandler()
    f = logging.Formatter('[NMVF] %(asctime)s %(levelname)s %(message)s')
    h.setFormatter(f)
    logger.addHandler(h)
logger.setLevel(logging.INFO)
