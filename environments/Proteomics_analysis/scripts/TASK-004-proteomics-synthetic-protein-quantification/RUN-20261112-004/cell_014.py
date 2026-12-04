import importlib.util
for x in ['numpy','pandas','scipy','statsmodels']:
 print(x,importlib.util.find_spec(x))
