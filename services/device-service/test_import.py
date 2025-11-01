import importlib
try:
    m = importlib.import_module('main')
    print('Imported main OK')
    print('Found app:', hasattr(m, 'app'))
except Exception as e:
    print('Import failed:', e)
    raise
