import pandas as pd
df=pd.read_csv("movie.csv")
print("Movie Dataset" )
print(df)
genre=input("\nEnter your favourite genre:")
recommended=df[df["Genre"].str.lower() ==genre.lower()]
if not recommended.empty:
    print("\nRecommended Movies:")
    print(recommended[["Movie","Rating"]])
else:
    print("\nNo Movie found for this genre.")