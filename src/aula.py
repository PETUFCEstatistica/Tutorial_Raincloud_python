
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
    bw= 0.3,                                          
    cut= 0,                                         
    scale="area",                                    
    width=.6,                                       
    inner=None,                                      
   )                           

#cria gráfico de pontos
ax=sns.stripplot( x = "age", y = "sex", data = titanic,  
    edgecolor = "white",                           
    size = 1.5,                          
    jitter = 1,                                     
    zorder = 0,                                     
)                                

#cria o boxplot
ax=sns.boxplot( x = "age", y = "sex", data = titanic, 
                        
    width = .1,                                   
    zorder = 1,                                   
    showfliers=False,                           
    boxprops = {'facecolor':"none"},

   


#ajustes esteticos gerais
ax.tick_params(axis='y', labelsize=9)     
ax.tick_params(axis='x', labelsize=9)      
ax.set_xlabel("")                         
ax.set_ylabel("")                            
plt.tight_layout()                        


plt.show()















#salvar gráfico

#plt.savefig("/home/kelvin/Área de trabalho/Kevin/PET/oficinas /Python_2025/Raincloud_python/docs/raincloud_plot_titanic.png", dpi=300, bbox_inches='tight')  #salva o gráfico









































