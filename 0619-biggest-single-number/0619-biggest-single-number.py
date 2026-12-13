import pandas as pd

def biggest_single_number(my_numbers: pd.DataFrame) -> pd.DataFrame:
    counts = my_numbers['num'].value_counts()

    biggest = counts[counts == 1].index.max()

    return pd.DataFrame({'num' : [biggest]})