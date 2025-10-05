import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

# 1

df = pd.read_csv("C:/Users/Julian Bruno/OneDrive/Escritorio/freecodecamp}/boilerplate-medical-data-visualizer-main/medical_examination.csv")
# 2.
imc = df["weight"] / (df["height"] / 100) ** 2
sobrepeso = imc > 25
df['overweight'] = sobrepeso.astype(int)

# 3
normalizar = {1:0,
                2:1,
                3:1}
df[["cholesterol", "gluc"]] = df[["cholesterol", "gluc"]].replace(normalizar)
df 

# 4
def draw_cat_plot():
    # 5 ,# 6, # 7, # 8
    df_cat = pd.melt(df,id_vars=["cardio"],value_vars=["cholesterol","gluc","smoke","alco","active","overweight"])

    df_cat = df_cat.rename(columns = {"value":"total"})
    

    fig = sns.catplot(df_cat,kind = "count",x = "variable", hue = "total", col = "cardio")


    # 9
    fig.savefig('catplot.png')
    return fig


# 10
def draw_heat_map():
    # 11
    df_heat = df_heat = df[df["ap_lo"] <= df["ap_hi"]]
    limite_altura_max = df_heat["height"].quantile(0.975)
    limite_altura_min = df_heat["height"].quantile(0.025)
    limite_peso_max = df_heat["weight"].quantile(0.975)
    limite_peso_min = df_heat["weight"].quantile(0.025)
    condicion_altura_max = df_heat["height"] <= limite_altura_max
    condicion_altura_min = df_heat["height"] >= limite_altura_min 
    condicion_peso_max = df_heat["weight"] <= limite_peso_max
    condicion_peso_min = df_heat["weight"] >= limite_peso_min 

    df_heat = df_heat[condicion_altura_max & condicion_altura_min & condicion_peso_min & condicion_peso_max]
    # 12
    corr = df_heat.corr()

    # 13
    mask = mask = np.triu(corr)

    # 14
    fig, ax = plt.subplots(figsize=(12, 12))

    # 15
    sns.heatmap(data = corr ,mask = mask, annot = True, fmt = ".1f",linewidths = 0.5)


    # 16
    fig.savefig('heatmap.png')
    return fig
