
#criar Gráfico Raincloud plot usando :

#data set titnanic

#colunas usadas 
#age
#sex





























 # importando as bibliotecas
import ptitprince as pt
import seaborn as sns
import matplotlib.pyplot as plt





























# importar dataset
titanic = sns.load_dataset("titanic")






























# criar a figura
f, ax = plt.subplots(figsize=(6, 4),)
































#Contruir o Semi-Violino
ax = pt.half_violinplot(x="age", y="sex", data=titanic, 
    bw= 0.3,                                           #controle de suavização
    cut= 0,                                          #corte das pontas
    scale="area",                                    #mantém a área dos violinos constante
    width=.6,                                        # largura do violino
    inner=None,                                      #omite as colunas internas
   )                            



























#cria gráfico de pontos
ax=sns.stripplot( x = "age", y = "sex", data = titanic,  
    edgecolor = "white",                            #cor da borda dos pontos
    size = 1.5,                                     #tamanho dos pontos
    jitter = 1,                                     #dispersão dos pontos
    zorder = 0,                                     #posição dos pontos
)                                


























#cria o boxplot
ax=sns.boxplot( x = "age", y = "sex", data = titanic, 
                        
    width = .1,                                     #largura do boxplot
    zorder = 1,                                    #camda de posição do boxplot
    showfliers=False,                               #não mostrar os outliers
    boxprops = {'facecolor':"none"},

   )


























#ajustes esteticos gerais
ax.tick_params(axis='y', labelsize=9)       #tamanho dos labels do eixo y
ax.tick_params(axis='x', labelsize=9)       #tamanho dos labels do eixo x
ax.set_xlabel("")                           #label do eixo x     
ax.set_ylabel("")                           #label do eixo y      
plt.tight_layout()                          #ajuste automatico a dimensão da janela                               




plt.show()















#salvar gráfico

#plt.savefig("/home/kelvin/Área de trabalho/Kevin/PET/oficinas /Python_2025/Raincloud_python/docs/raincloud_plot_titanic.png", dpi=300, bbox_inches='tight')  #salva o gráfico









































