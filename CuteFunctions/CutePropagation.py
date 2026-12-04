#pseudocode yay
# i will make a function that can see normal dist and possion first, those should be strings
#then they should draw random numbers from those dists with values for those
#they should then use thoser for the formula that is my input

dist=("normal","poisson","constant")
value=(2,8,0.1)
sigma=()


def propagate(dist, mean, uncert, func, samples ):
    h=1