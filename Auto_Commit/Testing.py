import datetime
#import zoneinfo
import tzlocal
import os
import subprocess
"""
now = datetime.datetime.now().astimezone()
print(str(now)) #2026-12-28 19:32:13.951075-05:00
"""

""" Testing
print(tzlocal.get_localzone()) # America/New_York
print()
current_time = datetime.datetime.now().astimezone(tzlocal.get_localzone())
print(current_time.strftime("%Z")) # EST
print(current_time.strftime("%z")) # -0500
offset = current_time.utcoffset()   
print(offset) # -1 day 19 hours compare  to utc
offset = current_time.utcoffset().total_seconds() / 3600 
print(offset) # -5.0 
"""

current_time = datetime.datetime.now().astimezone(tzlocal.get_localzone())
timezone = current_time.strftime("%Z" + "%z") [:-2]
print(current_time.strftime("%m-%d-%Y" " at "+"%H:%M:%S") + " (" + timezone + ")")
