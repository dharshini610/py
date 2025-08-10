import os

# Specify the directory you want to search in
directory = "."  # "." means current directory

# Loop through files in the directory
for filename in os.listdir(directory):
    if filename.endswith(".txt"):
        print(filename)
