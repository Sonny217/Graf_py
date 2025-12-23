import plotly.express as px
import pandas as pd

data = pd.DataFrame({
    "City": ["New York", "Los Angeles", "Chicago",
             "Houston", "Phoenix"],
    "Population": [84196, 39804, 27160,
                   23280, 16900]
})
fig = px.bar(data, x="City", y="Population",
             title="Population of Major US Cities",)
fig.show()