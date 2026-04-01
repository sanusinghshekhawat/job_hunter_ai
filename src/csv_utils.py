import pandas as pd


def save_results(results,path):

    df=pd.DataFrame(results)

    if "match_score" in df:

        df=df.sort_values(

        by="match_score",

        ascending=False

        )

    df.to_csv(path,index=False)

    return path