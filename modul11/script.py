import os
from typing import List

file_path='./example1.txt'
if os.path.isfile(file_path):
    file=open(file=file_path,mode='r')

    content=file.read()
    print(content)
    file.close()
else:
    file=open(file_path,'x')
    file.write('we created a file')
    file.close()


with open('./example.txt', 'r') as f:
    print(f.readline())


with open('./example.txt','a') as a:
    a.write('\nAppend a piece of text!\n')

with open(file_path,'w') as write_oper:
      write_oper('test file111\n')



lines:List[str]=['first line\n','second line\n', 'below we append ']

with open('new_file.txt','w+') as new:
    a.write('\nAppend a piece of text!\n')



