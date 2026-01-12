import os
base_name="project"
for i in range(1,31):
    folder_name=base_name+str(i)
    os.mkdir(folder_name)
    print("f")