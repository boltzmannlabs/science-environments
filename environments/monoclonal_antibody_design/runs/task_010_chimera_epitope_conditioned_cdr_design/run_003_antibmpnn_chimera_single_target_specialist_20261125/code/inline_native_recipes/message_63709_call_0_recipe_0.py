from sci_tools import terminal
import datetime
v=1795671400.2230394; st=1795672477.1573503
print("validated_at:",datetime.datetime.utcfromtimestamp(v))
print("new leaf started_at:",datetime.datetime.utcfromtimestamp(st))
print("started >= validated:",st>=v)
