line = 'Your session has expired. The form remembers nothing, but the deadline remembers everything.'
import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as out:
    out.write(line + "\n")
print(line)
