# importando as bibliotecas
import ptitprince as pt
import seaborn as sns
import matplotlib.pyplot as plt
import matplotlib.collections as clt



# importar dataset
titanic = sns.load_dataset("titanic")

# criar a figura
f, ax = plt.subplots(figsize=(6, 4),)


#Contruir o Semi-Violino
ax = pt.half_violinplot(x="age", y="sex", data=titanic, 
    bw=.3,                                           #controle de suavização
    cut=0.,                                          #corte das pontas
    scale="area",                                    #mantém a área dos violinos constante
    width=.6,                                        # largura do violino
    inner=None,                                      #omite as colunas internas
    orient="h")                                      #orientação horizontal


#cria gráfico de pontos
ax=sns.stripplot( x = "age", y = "sex", data = titanic,  
    edgecolor = "white",                            #cor da borda dos pontos
    size = 1.5,                                     #tamanho dos pontos
    jitter = 1,                                     #dispersão dos pontos
    zorder = 0,                                     #posição dos pontos
    orient = "h")                                   #orientação horizontal                    


#cria o boxplot
ax=sns.boxplot( x = "age", y = "sex", data = titanic, 
    color = "black",                                #cor do boxplot
    width = .1,                                     #largura do boxplot
    zorder = 10,                                    #camda de posição do boxplot
    showcaps = True,                                #mostrar as extremidades
    showfliers=False,                               #não mostrar os outliers
    orient = "h",                                   #orientação horizontal
 
    #customização dos elementos do boxplot
    whiskerprops = {'linewidth':1, "zorder":10,},               #bigodes
    boxprops = {'linewidth':1,'facecolor':"none", "zorder":10}, #caixa
    medianprops = {'linewidth':1.5,  "zorder":11},              #mediana
    capprops = {'linewidth':1, "zorder":10}                     #extremidades
    
   )

#ajustes esteticos gerais
ax.tick_params(axis='y', labelsize=9)       #tamanho dos labels do eixo y
ax.tick_params(axis='x', labelsize=9)       #tamanho dos labels do eixo x
ax.set_xlabel("")                           #label do eixo x     
ax.set_ylabel("")                           #label do eixo y      
plt.tight_layout()                          #ajuste automatico a dimensão da janela                               

plt.show()