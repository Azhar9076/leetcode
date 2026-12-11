import pandas as pd

def combine_two_tables(person: pd.DataFrame, address: pd.DataFrame) -> pd.DataFrame:
    new = pd.merge(person[['personId','firstName', 'lastName']], address[['personId','city', 'state']], on = 'personId', how='left')

    return new[['firstName', 'lastName', 'city', 'state']]