import numpy as np 
import matplotlib.pyplot as plt 
import pandas as pd 

#loading in data 
data = pd.read_csv("./phi4_results.csv" , dtype=float) 

chi_A = data["chi_A"] 
chi_M =data["chi_M"] 

beta = data["beta"]

#general functions 
def avg(numbers): 
    sum = 0 
    for x in numbers: 
        sum += x 
    return sum / len(numbers) 


def error(chi,L): 
    return np.sqrt(chi)/L 

def field_guess(data,h): 
    if h == 0: 
        data1 = data[0:14] 
        data2 = data[15:29] 
        data3 = data[30:44] 

    if h == 1: 
        data1 = data[45:59] 
        data2 = data[60:74] 
        data3 = data[75:89] 

    if h == 2: 
        data1 = data[90:104] 
        data2 = data[105:119] 
        data3 = data[120:134] 

    return np.asarray(data1) , np.asarray(data2) , np.asarray(data3)  



#analysing data 

beta_h0 = field_guess(beta ,0) 
beta_h1 = field_guess(beta ,1) 
beta_h2 = field_guess(beta ,2) 

def error_arrays(chi , h ): 
    chi_h = np.asarray(field_guess(chi ,h)) 
    lattice_sizes = [8,12,16] 

    sol = np.zeros_like(chi_h , dtype=float)

    for i ,  L in enumerate(lattice_sizes): 
        for j in range(14): 
            sol[i,j] = error(chi_h[i,j] , L ) 
    return sol 

def avg_errors(chi , h): 
    averages = [] 
    for i in range(3): 
        value = avg(error_arrays(chi_M,h)[i,:])
        averages.append(value) 
    return averages 

chi_m_h0_errors = error_arrays(chi_M,0)
chi_m_h1_errors = error_arrays(chi_M,1)
chi_m_h2_errors = error_arrays(chi_M,2)

chi_m_h0_average = avg_errors(chi_M ,0) 
chi_m_h1_average = avg_errors(chi_M ,1) 
chi_m_h2_average = avg_errors(chi_M ,2) 

print(chi_m_h0_average)
print(chi_m_h1_average)
print(chi_m_h2_average)

lattice_sizes = [8,12,16]


for i,j in enumerate(lattice_sizes): 
        plt.plot(beta_h0[i] , chi_m_h0_errors[i,:] , "o--" , label =f"L= {j}")
plt.xlabel(r"$\beta$" , fontsize = 15)  
plt.ylabel(r"$\sqrt{\sigma_{M}^2}$" , fontsize = 15) 
plt.tick_params("both" , labelsize = 15) 
plt.legend(fontsize = 15)
plt.show() 



for i,j in enumerate(lattice_sizes): 
        plt.plot(beta_h1[i] , chi_m_h1_errors[i,:] , "o--" , label =f"L= {j}")
plt.xlabel(r"$\beta$" , fontsize = 15)  
plt.ylabel(r"$\sqrt{\sigma_{M}^2}$" , fontsize = 15) 
plt.tick_params("both" , labelsize = 15) 
plt.legend(fontsize = 15)
plt.show() 


for i,j in enumerate(lattice_sizes): 
        plt.plot(beta_h2[i] , chi_m_h2_errors[i,:] , "o--" , label =f"L= {j}")
plt.xlabel(r"$\beta$" , fontsize = 15)  
plt.ylabel(r"$\sqrt{\sigma_{M}^2}$" , fontsize = 15) 
plt.tick_params("both" , labelsize = 15) 
plt.legend(fontsize = 15)
plt.show() 


