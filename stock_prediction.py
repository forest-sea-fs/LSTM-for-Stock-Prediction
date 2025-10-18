import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

import torch
import torch.nn as nn

# 我们只关心收盘价
data = pd.read_csv("TSLA.csv")
data = data[['Date', 'Close']]

# 将日期列转换为Pandas日期类型
data['Date'] = pd.to_datetime(data['Date'])
plt.plot(data['Date'], data['Close'])
# plt.show()

from copy import deepcopy as dc
def prepare_dataframe_for_lstm(df, n_steps):
    '''
    为lstm提供序列数据.获取每一天的前n_steps天收盘价作为x，来预测当天收盘价y
    :param df: 数据
    :param n_steps: 回溯窗口 
    :return: 修改后的数据
    '''
    df = dc(df)

    df.set_index('Date', inplace=True)
        # 创建数据框的深拷贝,并将索引设置为日期

    for i in range(1, n_steps+1):
        df[f'Close(t-{i})'] = df['Close'].shift(i)
    df.dropna(inplace=True)
    return df
lookback = 7
shifted_df = prepare_dataframe_for_lstm(data, lookback)
# print(shifted_df)

shifted_df_as_np = shifted_df.to_numpy()

# 数据标准化
from sklearn.preprocessing import MinMaxScaler

scaler = MinMaxScaler(feature_range=(-1, 1)) # 范围定为（-1，1）
shifted_df_as_np = scaler.fit_transform(shifted_df_as_np)

X = shifted_df_as_np[:, 1:]
X = dc(np.flip(X,axis=1))
# X必须深拷贝并且  翻转->因为之前的数据x_1是close(t-1)，但是LSTM希望的是close(t-7) = x_1,这样才能一次次预测
y = shifted_df_as_np[:, 0]
# print(X.shape, y.shape)

# 分割数据集 95%训练 5%预测
split_index = int(len(X) * 0.95)
X_train, X_test = X[:split_index], X[split_index:]
y_train, y_test = y[:split_index], y[split_index:]
# print(X_train.shape, y_train.shape, X_test.shape, y_test.shape)

# pytorch要求，LSTM需要是三维的，所以重构X,y
X_train = X_train.reshape((-1, lookback, 1))
X_test = X_test.reshape((-1, lookback, 1))
y_train = y_train.reshape((-1, 1))
y_test = y_test.reshape((-1, 1))
# print(X_train.shape, y_train.shape, X_test.shape, y_test.shape)

# 以上是numpy格式，使用pytorch要转为Tensor数据类型
X_train = torch.tensor(X_train).float() # .float()是为了确保是浮点型
X_test = torch.tensor(X_test).float()
y_train = torch.tensor(y_train).float()
y_test = torch.tensor(y_test).float()
# print(X_train.shape, y_train.shape, X_test.shape, y_test.shape)
