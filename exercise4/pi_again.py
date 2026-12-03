import numpy as np 
import matplotlib.pyplot as plt
from jackknife import jackknife_estimation 
import time 

begin = time.time()
def vector(dimensions): 
    return np.random.uniform(-1,1,dimensions) 

def average(numbers): 
    sum = 0.0 
    for x in numbers: 
        sum += x 
    return sum / len(numbers) 

def variance(numbers): 
    sum2 = 0.0 
    x_bar = average(numbers) 
    for x in numbers: 
        sum2 += (x-x_bar)**2 
    return sum2 /(len(numbers) - 1 ) 

def vector_squared(vector):
    sum = 0.0 
    for x in vector: 
        sum += x**2 
    return sum 

def blocking(data , nb): 
    data = np.asarray(data) 

    N = len(data) 
    M = N // nb 

    blocked_data = data[:M*nb].reshape(M,nb).mean(axis=1) 
 
    mean = average(blocked_data)
    error = np.sqrt(variance(blocked_data)) 

    return mean , error 

def simulation(N_samples): 
    pi_counter = 0 
    pi_approx = [] 

    for n in range(1 , N_samples+1): 
        x = vector(10)

        if vector_squared(x) <=1 : 
            pi_counter += 1 

        solution = (2**10 * 120 * pi_counter / n )**(1/5)  
        pi_approx.append(solution) 
        
    mean = average(pi_approx) 
    error = np.sqrt(variance(pi_approx)) 
    return pi_approx , mean , error 

pi_approx , mean  , error = simulation(100000)

blocksizes = np.linspace(1000 , 50000 , 30).astype(int) 

blocked_mean = [] 
blocked_error = [] 


for i in blocksizes: 
    mean_block , error_block = blocking(pi_approx , i ) 
    blocked_mean.append(mean_block)
    blocked_error.append(error_block) 

end = time.time()  
elapsed_time = end - begin 

mean_jk , error_jk = jackknife_estimation(np.mean ,pi_approx ,33000) 

print(mean_jk , error_jk)

plt.semilogx(blocksizes , blocked_mean) 
plt.title(f"elapsed time : {elapsed_time:.2f} s") 
plt.show() 
