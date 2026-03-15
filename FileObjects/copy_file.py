# Copy the text line by line 

with open('FileObjects/test.txt','r') as rf:
    with open('FileObjects/readme_copy.txt','w') as wf:
        for line in rf:
            wf.write(line)
with open('FileObjects/readme_copy.txt','r') as f:
    print(f.read())

# copy the image


with open('FileObjects/launch.png','rb') as rf:
    with open('FileObjects/launch_copy.png','wb') as wf:
        for line in rf:
            wf.write(line)

# copy the image specified chunk size and while loop

with open('FileObjects/launch.png','rb') as rf:
    with open('FileObjects/launch_copy.png','wb') as wf:
        chunk_size =4096
        rf_chunk = rf.read(chunk_size)
        while(len(rf_chunk)>0):
            wf.write(rf_chunk)
            rf_chunk = rf.read(chunk_size)

# copying all at once

with open('FileObjects/launch.png','rb') as rf:
    with open('FileObjects/launch_copy.png','wb') as wf:
        rf_content = rf.read()
        wf.write(rf_content)