import pandas as pd
import numpy as np
from sympy.codegen import Print
def numpy_oper():
   df=pd.read_csv('./test.csv')
   print(df.head())


#structure- tabelat ne excel dhe tabelat sql
#semistructure - json,csv - coma separated values /csv / xml
#unstructure - videdot edhe fotot qe smujna mi qit ne tabela
#kaggle - web ku njerzt  qeesin data sets


arr_2d=[[2,4,6,8,10],[1,3,5,7,9],[8,1,2,3,]]
print(arr_2d.ndim)
print(arr_2d.shape)
#for arr in arr_2d:
    #for value in arr:
        #print(value)
#per mi qit krejt t dhanat


print(np.sum(arr_2d[1]))

def pandas_oper():
    products = ['apples','mangos','grapes']
    revenues_in_euro=[100,150,500]

    sales_series=pd.Series(revenues_in_euro,index=products)
    print(sales_series['grapes'])

def dataframes():
    data={'name':['person1','person2','person3'],
          'age':[30,35,45],
          'city':['prishtina','london','berlin']}

    df=pd.DataFrame(data)
    print(df)

def read_csv_file():
    file_path='C:\\Users\\Student\\Downloads\\2026-quarter.csv'

    df=pd.read_csv(file_path)
    print(np.unique(df['series_title_1']))


    print(df.columns)
    print(df.groupby('series_title_1').size())

def main():
    #pandas_oper()
    dataframes()

if __name__=="__main__":
    main()