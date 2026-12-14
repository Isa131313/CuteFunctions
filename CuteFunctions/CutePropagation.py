#pseudocode yay
# i will make a function that can see normal dist and possion first, those should be strings
#then they should draw random numbers from those dists with values for those
#they should then use thoser for the formula that is my input

from _collections_abc import Callable
import numpy as np
import random


def propagate(values:list[list], func:callable, n_samples:int )-> tuple[list,float,float]:
    """Describtion
    This functions takes same values with certain uncertainties or distributions and uses them on a function to do error propagation

    Args
    First argument is all values, including the distribution thry are following. example is Values=[(gauss,mean, sigma),(poisson, lambda),(constant,mean),(emperical, numbers)]
    Second argument is the function that you want to do propagation on. You need to define this beforehand.
    Third is the number of samples you want to do your monte carlo with. The bigger the number, the better data but also longer runtime. 

    Returns
    this function returns a list with the final value of your function, but with the errors included. so you gte the distrubuton of your function with those values.
    It also returns the mean value and standard deviation of the data list.

    Raises
    Do not give empty stuff. Do not use parameters in the function that you will not use. Put it in the correct order. Do not put in values that you will not use in the function, 
    and put the parameters in the same order as the values in your values list. othherwise code will get very sad.

    Example
    If i plug in a list with values, a function and a number of samples, it will return the value of the function, but as an array with errors calculated. also it will retun mean and std.



    """
    rng=np.random.default_rng(42)
    sample_tot=[]
    for i in range (len(values)):
        if values[i][0]=="gauss":
            sample = rng.normal(loc=values[i][1], scale=values[i][2], size=n_samples)
           

        if values[i][0]=="poisson":
            sample =rng.poisson(lam=values[i][1], size=n_samples)
            

        if values[i][0]=="constant":
            sample=np.ones(n_samples)*values[i][1]

        if values[i][0]=="empirical":
            sample = rng.uniform(values[i][1], values[i][2], n_samples)

        if values[i][0]=="random": 
           sample = np.random.uniform(values[i][1], values[i][2], n_samples)

        sample_tot.append(sample)
        
   

    final_value=func(*sample_tot)
    new_mean=np.mean(final_value)
    new_std=np.std(final_value)
    return (final_value, new_mean, new_std)

