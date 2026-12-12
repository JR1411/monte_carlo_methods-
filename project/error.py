import numpy as np 
import matplotlib.pyplot as plt 
import pandas as pd 

#loading in data 
data = pd.read_csv("./phi4_results.csv") 

chi_A = data["chi_A"] 
chi_M = data["chi_M"] 

beta = data["beta"]

#general functions 
def avg(numbers): 
    sum = 0 
    for x in numbers: 
        sum += x 
    return sum / len(numbers) 


def error(chi , L ): 
    return np.sqrt(chi) / (L)  

def field_guess(data , h): 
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

    return data1 , data2 , data3 

#analysing data 
chi_a_h0 = field_guess(chi_A , 0) 
chi_a_h1 = field_guess(chi_A , 1) 
chi_a_h2 = field_guess(chi_A,2) 


chi_m_h0 = field_guess(chi_M ,0) 
chi_m_h1 = field_guess(chi_M ,1) 
chi_m_h2 = field_guess(chi_M ,2)  


beta_h0 = field_guess(beta ,0) 
beta_h1 = field_guess(beta ,1) 
beta_h2 = field_guess(beta ,2) 

chi_a_l8_h0_error = error(chi_a_h0[0] ,8) 
chi_a_l12_h0_error = error(chi_a_h0[1] ,12) 
chi_a_l16_h0_error = error(chi_a_h0[2] ,16)  


chi_a_l8_h1_error = error(chi_a_h1[0] ,8) 
chi_a_l12_h1_error = error(chi_a_h1[1] ,12) 
chi_a_l16_h1_error = error(chi_a_h1[2] ,16)  


chi_a_l8_h2_error = error(chi_a_h2[0] ,8) 
chi_a_l12_h2_error = error(chi_a_h2[1] ,12) 
chi_a_l16_h2_error = error(chi_a_h2[2] ,16)  


chi_m_l8_h0_error = error(chi_m_h0[0] , 8) 
chi_m_l12_h0_error = error(chi_m_h0[1] , 12) 
chi_m_l16_h0_error = error(chi_m_h0[2] , 16) 


chi_m_l8_h1_error = error(chi_m_h1[0] , 8) 
chi_m_l12_h1_error = error(chi_m_h1[1] , 12) 
chi_m_l16_h1_error = error(chi_m_h1[2] , 16) 


chi_m_l8_h2_error = error(chi_m_h2[0] , 8) 
chi_m_l12_h2_error = error(chi_m_h2[1] , 12) 
chi_m_l16_h2_error = error(chi_m_h2[2] , 16) 

avg_error = avg(chi_a_l8_h0_error) 
print(avg_error)


plt.plot(beta_h1[0] , chi_a_l8_h1_error,"o--") 
plt.plot(beta_h1[1] , chi_a_l12_h1_error,"o--") 
plt.plot(beta_h1[2] , chi_a_l16_h1_error,"o--")  
plt.show() 
