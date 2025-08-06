# Two types of modules in python
# - Builtin Module
# - External Module

import math
import mymodule
import requests

print(math.sqrt(25))
mymodule.hello()
r = requests.get("https://www.github.com")
print(r.text)
print()
