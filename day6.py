import pandas as pd

# data = {
#     'Name': ['Anish', 'Sanam', 'Ganesh'],
#     'Age': [25, 30, 35],
#     'City': ['SuryaBinayak', 'KamalBinayak', 'SallaGhari']
# }
# df = pd.DataFrame(data)
# print(df)

# labels = ['Anish','Sanam','Ganesh']
# my_list = [1,4,5]
# print(pd.Series(labels))
# familiarity_with_python = {'Sanam' : 1,'Rajindar' : 4,'Subin' : 5}
# print(familiarity_with_python)
# print(pd.Series(data=labels,index=my_list))
# print(pd.Series(familiarity_with_python))

# jan_sales = pd.Series([1200,5200,100,11000],index = ['USA','UK','France','Germany'])
# feb_sales = pd.Series([1200,5200,100,1100],index = ['USA','UK','France','Germany'])
# print(jan_sales + feb_sales)



time = pd.Series(['2026-05-17'])
print(time)
print(pd.to_datetime(time))