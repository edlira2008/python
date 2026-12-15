import os
from typing import List

from narwhals.selectors import string

file_path='./example1.txt'
if os.path.isfile(file_path):
    file=open(file=file_path,mode='r')
    #r - read

    content=file.read()
    print(content)
    file.close()
else:
    file=open(file_path,'x')
    #x u kan me kriju file nese nuk osht po nese o gjun error
    #EXLUSIVE
    file.write('we created a file')
    file.close()


with open('./example.txt', 'r') as f:
    print(f.readline())


with open('./example.txt','a') as a:
    a.write('\nAppend a piece of text!\n')

with open(file_path,'w') as write_oper:
      write_oper.write('test file111\n')



lines:List[str]=['first line\n','second line\n', 'below we append ']

with open('new_file.txt','w+') as new:
    #W+ nese osht e shkrun nese sosht e bon/E KRIJON
    content=open('./example.txt','r').readlines()
    for line in content:
        lines.append(line)
    new.writelines(lines)



def seek_for_line(char_index,fp)->None:
    with open(fp,'r') as file_r:
        file_r.seek(char_index) #shift t line i caktuar
        print(file_r.readline()) #vetem e lexin rreshtin



def write_binary(data)->None:
    with open('test1.bin','wb+') as bin_file:
        bin_file.write(data)


def read_binary()->None:
    with open('test1.bin','rb') as bin_file:
        print(bin_file.read())




def string_operations2():
    s='  xyz'
    print(len(s)) #5
    print(len(s.strip())) #3
    with open('new_file.txt', 'r+') as string:
        content = string.read()
        content=content.split() #by default merr space si ndares

        for word in content:
            print(word)


#replqace - string


def main()->None:
    seek_for_line(25,'./example.txt')

    binary_data=b'this is some binary data'
    write_binary(binary_data)
    read_binary()


    #string_operations1()
    #string_operations2()




if __name__=='__main__':
    main()