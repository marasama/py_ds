from decimal import Decimal
from time import time

print("Seconds since January 1, 1970 {:,} or {}", time(), format(Decimal(time())))
