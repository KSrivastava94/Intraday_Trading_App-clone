import pandas as pd

def moving_average_strategy(stock_df):
    stock_df['fast_ma'] = stock_df['close_price'].rolling(window=5).mean()
    stock_df['slow_ma'] = stock_df['close_price'].rolling(window=20).mean()

    stock_df['signal'] = 'HOLD'
    for i in range(1, len(stock_df)):
        if stock_df['fast_ma'].iloc[i] > stock_df['slow_ma'].iloc[i] and \
           stock_df['fast_ma'].iloc[i-1] <= stock_df['slow_ma'].iloc[i-1]:
            stock_df.at[stock_df.index[i], 'signal'] = 'BUY'
        elif stock_df['fast_ma'].iloc[i] < stock_df['slow_ma'].iloc[i] and \
             stock_df['fast_ma'].iloc[i-1] >= stock_df['slow_ma'].iloc[i-1]:
            stock_df.at[stock_df.index[i], 'signal'] = 'SELL'
    return stock_df[['timestamp', 'close_price', 'signal']]

