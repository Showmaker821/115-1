import pandas as pd

# 1. 先用 list 建立 stock1 (pandas Series)
data_list = [120, 80, None, 60, 95, None, 110]
stock1 = pd.Series(data_list)

# 2. 加入指定索引建立 stock2
index_labels = ['Apple', 'Banana', 'Orange', 'Mango', 'Grape', 'Peach', 'Melon']
stock2 = pd.Series(data_list, index=index_labels)

# 3. 將 stock2 轉為字典 stock3
stock3 = stock2.to_dict()

# 4. 依序輸出各項結果
print("stock1")
print(stock1)
print()

print("stock2")
print(stock2)
print()

print("stock3")
print(stock3)
print()

print("Banana 庫存：", stock2['Banana'])
print()

print("缺失值檢查：")
print(stock2.isnull())
print()

print("缺失值數量：", stock2.isnull().sum())

# 5. 將 stock2 存檔為 0520_stock1.csv
stock2.to_csv('0520_stock1.csv', header=['Stock'])