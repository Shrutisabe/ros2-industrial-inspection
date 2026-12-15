import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/dell/industrial_inspection_ws/install/industrial_inspection_pkg'
