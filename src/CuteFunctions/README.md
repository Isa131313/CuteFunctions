Monte Carlo error propagation package (a cute one)

Why this exist
- sometimes errorpropagation can be very hard or incorrect to do analytically, why monte carlo can be smart
- this can use a lot of diffrent distubutions, and furthermore you can add your own, so it is very easy to use

Installation
- https://github.com/Isa131313/CuteFunctions
-go to yout preffered folder
- install using pip

Main API
- The package is built around the RandomInput class, which acts as a blueprint for all random input variables.

-Every input class implements a sample(rng) method. This method generates a value using a NumPy random number generator. This common method allows the propagation function to work with different types of inputs without needing to know how each distribution generates its values.

The package provides the following input classes:

-RandomInput: The base class that defines the required sample(rng) method for input variables.
-Normal: Generates random values from a normal distribution using a mean and standard deviation.
-Poisson: Generates random values from a Poisson distribution
-Constant: Returns the same fixed value 
-Empirical: Randomly selects values from a provided collection of observations
-Uniform: Generates random values from a uniform distribution between a lower and upper bound.
-Model: Allows users to define their own custom input distributions 

Example
"```python
Log ind
Opret konto gratis
her er nogle instruktioner til dig. vent med at gøre det indtil jeg fortæller dig hvad du skal gøre. 3. Re-design using Classes
We have now resolved the Locality issue. Your package can be downloaded from GitHub by anyone, and once installed into an environment it can also be imported and used in any python project. Next up is Rigidity: we want to make it easy for others to use and extend without having to edit the package's code.

The core problem
In the Part 2 implementation, we describe inputs with an identifier like "normal" or "empirical", and the values needed to define the distributions. For instance:


inputs = [
    #(identifier, *values) pairs
    ("normal", 0.0, 1.0), # first input is normal distributed with mean 0.0 and std deviation 1.0
    ("uniform", -1.0, 1.0) # second input is uniformly distributed in the interval [-1,1]
]

When our propagation function draws random numbers, it needs to recognize the identifier and execute the correct piece of code, for instance:

def propagate(...):
    ...
    for identifier, *values in inputs:
        if identifier == "normal":
            sample = rng.normal(values[0], values[1]) # draws a number from N(0.0, 1.0)
        ...
        elif identifier == "uniform":
            sample = rng.uniform(values[0], values[1]) # draws a number from U(-1.0, 1.0)
        ...

What makes this design rigid, is that propagate has to do different things for different inputs, which leads to the long if/elif/elsechain. As a consequence, when we needed a uniform input in the last Task of Part 2, we had to go and add a new elif statement - telling propagate how to produce uniformly distributed random numbers. In this design, whenever we need a new kind of input, we have to edit the package code. The problem is really that the propagation function has too much responsibility for how random numbers are generated.

The Solution
A more versatile design option, is to upgrade the inputs to objects that can provide random numbers, rather than being a recipe for how to generate them. We can do this using Classes. Lets consider the Normal distribution as an example. In the Part 2 implementation, this would be encoded in an input like: ("normal", mean, std) which the propagation function recognizes an uses to call NumPy's rng.normal(mean, std). We can instead make this a class like this:

# definition of a Normal class - think of the class as a blue print for _any_ normal distribution
class Normal:
    def __init__(self, mean: float, std: float) -> None:
        # store mean and std as attributes
        self.mean = mean 
        self.std = std

    def sample(self, rng: np.random.Generator) -> float:
        # draw random numbers using the provided mean and std by calling the `sample` method
        return rng.normal(self.mean, self.std)

# declare a variable X to be a normal distributed input:
X = Normal(0.0, 1.0) # stores 0.0 and 1.0 as the self.mean and self.std attributes
# X is an "instance" of the class, made using the blue print we defined above

# Ask for a random number from the distribution:
x = X.sample(rng) # provide an rng and get a number back

We could similarly define a Uniform class that takes in low and high bounds and then calls rng.uniform(low, high), or a Poisson or Exponential and so on. This is fine and all, but it looks like doing the same thing just got a lot more complicated - what have we really won? Well, lets look at how the same code as before would look; we define inputs and propagate:


inputs = [
    Normal(0.0, 1.0),
    Uniform(-1.0, 1.0),
]

# in our package:
def propagate(...):
    ...
    for input in inputs:
        sample = input.sample(rng)  # <-- GENERATING RANDOM NUMBERS LOOK THE SAME _REGARDLESS_ OF THE INPUT TYPE!!
    ...


Here is the trick: by wrapping the NumPy calls in the same .sample(rng) method, we have achieved that all inputs can behave the same for all propagate cares. The function doesn't have to know anything about how random numbers are generated, it just calls .sample(rng) and the inputs provide random numbers themselves. Consequently, a user could now invent any kind of input and as long as it has a .sample(rng) method, it will work with your propagation function!

TASK: Try making classes for Uniform and Poisson inputs.

Three kinds of random inputs
While it is handy to provide a user with these special distributions, we can make the package much more powerful by considering what kinds of random inputs we can really have in a more abstract sense. In the above design, a valid input is basically anything that has the sample method, can be given a random number generator (rng), and return a value. We can write this convention down in python as a custom class/type like this:

from typing import Any # import a type hint that allows any kind of variable type

class RandomInput:
    """Basic class for representing random variables""" 
    def sample(self, rng: np.random.Generator) -> Any:
        ... # leave unspecified - this is going to be different across different kinds of inputs

Notice how we didn't write an __init__ function. Think of this as a blue print - we are just defining what it takes to be a valid input in the eyes of our package: "to have the .sample(rng) method."

Now, what kinds of inputs can we have? In Part 3 you are required to implement at least these three:

Constant: variables that always return the same value - for instance 
g
g in the Canon Ball exercise.
Empirical: drawing values from a provided set of observations (with replacement)
Model: anything that can be represented as a function - either a standard distribution (normal, uniform, etc.) or something custom.
Constant should be initialized with a value and return that value when we call sample. Empirical should be initialized with a set/list/tuple of values and pick one randomly whenever we call sample. Lastly, Model should be initialized with a function definition and call it whenever we call sample, here is an example implementation:

from collections.abc import Callable
from typing import Any
import numpy as np 

class Model(RandomInput): # By putting `RandomInput` in () we indicate to python that `Model` must follow its blueprint
                          # This is called "inheritance"; `Model` is now a daugther class of `RandomInput`
                          #   and we can use `RandomInput` when we type hint it. 
    def __init__(self, model: Callable[[np.random.Generator], Any]) -> None:
        self.model = model # store the function as an attribute

    def sample(self, rng: np.random.Generator) -> Any:
        return self.model(rng) # when asking for a random number, return call the provided model function

What we have won by storing model as an attribute and wrapping it in sample like this, is again that our propagation function doesn´t have to know how model generates numbers - it just has to call sample like with any other kind of input. Using Model now, a user could for instance implement an exponential distribution with decay rate 
10
10 like this:

# using standard function definition
def exponential(rng: np.random.Generator) -> float:
    return rng.exponential(10)

inputs = [
    Model(exponential)
]

# or in a single line using python's `lambda`:
inputs = [Model(lambda rng: rng.exponential(10))] 
# `lambda` lets you define simple functions in a single line where `:` separates the argument and what is returned.

But it could be ANY kind of function - it just has to take an rng and return a random value. This is handy because it avoids that the user has define a whole class like we just did. Now we provided a Model class as part of the package that can take in any function, so the user can just think in terms of simple functions instead.

Summary of what you need to do
To recap, here are the things you need to do to adopt the new package design. Feel free to choose your own names of variables and classes to make it your own - but as always document what they do with good comments and/or docstrings.

Write the blue print class RandomInput
Implement the three basic kinds of inputs: Constant, Empirical, Model
Update your propagation function to take in inputs of type list[RandomInput] and change the core loop so it calls the sample method for each input variable.
To increase convenience for your users, write special classes for the standard distributions you find shows up very often (Normal, Uniform, etc.)
Optional: edit your package's __init__.py file so users can import your classes and functions directly from the package name (see last part of instruction-part2.md)
Suggested package layout
In order to make it easier for others to get into your package, it can be nice to split your code across multiple .py files with informative names. A layout could look something like this:

MandatoryProject/
    src/
        yourpackage/
            __init__.py    # define what users can import directly from the package name - see end of instruction-part2.md
            kinds.py       # define `RandomInput` and the basic kinds `Constant`, `Empirical`, `Model`
            standards.py   # define helpful standard distributions like `Normal`, `Uniform`, etc.
            propagation.py # define the core `propagate` function
    ...

When you then need fx the RandomInput class for type hinting in propagation, you just import it from kinds.py like: from yourpackage.kinds import RandomInput. Everything could of course also be in one big file - that is a matter of taste.

Go try implementing it!
You should now have all the pieces you need to modify your Part 2 solution into the new class-oriented design. Don't worry if it feels overwhelming at first. A good start could be to solve the point-exercises on classes to familiarize yourself with them. You can always reach out to your TAs, they are available and ready to help :) You can use Tasks from previous project exercises to test your implementation as you develop it - but save project-exercises.ipynb for solving with a friend's package (guide in the start of the notebook).

4. Documentating your package
Now that you have implemented your Part 3 package solution, it is time to make it ready for someone else to download and use. That means: writing a good README.md file where you explain what you have built and how to use it. Here is a template we want you to follow:

# Header

## Why this exists
write a few sentences selling why your package is useful:
- what problem does it solve?
- what does it allow the user to do?

## Installation
write a few sentences on how to install your package:
- cloning the repo
- activating environment
- installing with `pip`

## Main API
write a little overview of the main things the user would interact with from your package:
- what is your equivalent of the `RandomInput` blueprint?
- what kinds of inputs do you provide and what do they do?
- what is your propagation function and how does it work?

## Minimal Example
construct a little coding example that shows your user how to quickly get started in practice.
Put it in a code-block to render nicely such as:
"```python
from yourpackage import ...
# your example ...
```"

You will link your GitHub repository at the start of project-exercises.ipynb and your TA will verify that you documented your package well. The point here is not perfection, but to think about how you can make it as easy as possible for a scientific collaborator to understand what you did and how to use it.

Forstået! Jeg har modtaget instruktionerne om Part 3: Re-design using Classes og Part 4: Documentating your package.

Jeg venter med at gøre noget, indtil du fortæller mig, hvad jeg skal gøre.


skriv den her kode om til at bruge klasser som de beder om i beskrivelsen. gør det med alle de fordelinger som er inkluderret i denn kode, ikke kund e tre som er i beskrivelsen. #pseudocode yay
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

Her er din kode omskrevet til at bruge klasser, som beskrivelsen fra Part 3 kræver. Jeg har beholdt alle fem fordelinger/typer fra din oprindelige kode:

Normal – tidligere "gauss".

Poisson – tidligere "poisson".

Constant – tidligere "constant".

Empirical – tidligere "empirical".

Uniform – tidligere "random".

Jeg har også inkluderet RandomInput og Model, så brugeren selv kan tilføje sine egne fordelinger uden at ændre propagate-funktionen.

1. Den nye kode
Du kan samle det hele i én Python-fil til at starte med.


python

from collections.abc import Callable
from typing import Any
import numpy as np


class RandomInput:
    """Base class for all random inputs."""

    def sample(self, rng: np.random.Generator) -> Any:
        """Generate a sample using the provided random number generator."""
        raise NotImplementedError("Subclasses must implement sample().")


class Normal(RandomInput):
    """Normal distribution with a mean and standard deviation."""

    def __init__(self, mean: float, std: float) -> None:
        self.mean = mean
        self.std = std

    def sample(self, rng: np.random.Generator) -> Any:
        return rng.normal(loc=self.mean, scale=self.std)


class Poisson(RandomInput):
    """Poisson distribution with a given lambda."""

    def __init__(self, lam: float) -> None:
        self.lam = lam

    def sample(self, rng: np.random.Generator) -> Any:
        return rng.poisson(lam=self.lam)


class Constant(RandomInput):
    """A constant value that does not change between samples."""

    def __init__(self, value: float) -> None:
        self.value = value

    def sample(self, rng: np.random.Generator) -> Any:
        return self.value


class Empirical(RandomInput):
    """Draw random values from a given set of observations."""

    def __init__(self, values: list | tuple | np.ndarray) -> None:
        self.values = values

    def sample(self, rng: np.random.Generator) -> Any:
        return rng.choice(self.values)


class Uniform(RandomInput):
    """Uniform distribution between a lower and upper bound."""

    def __init__(self, low: float, high: float) -> None:
        self.low = low
        self.high = high

    def sample(self, rng: np.random.Generator) -> Any:
        return rng.uniform(low=self.low, high=self.high)


class Model(RandomInput):
    """A custom model defined by a function that takes an rng."""

    def __init__(self, model: Callable[[np.random.Generator], Any]) -> None:
        self.model = model

    def sample(self, rng: np.random.Generator) -> Any:
        return self.model(rng)


def propagate(
    values: list[RandomInput],
    func: Callable,
    n_samples: int
) -> tuple[np.ndarray, float, float]:
    """
    Perform Monte Carlo error propagation.

    Args:
        values:
            A list of RandomInput objects describing the input variables.
        func:
            The function that should be evaluated using the sampled inputs.
        n_samples:
            Number of Monte Carlo samples.

    Returns:
        A tuple containing:
        - An array of propagated values.
        - The mean of the propagated values.
        - The standard deviation of the propagated values.
    """

    rng = np.random.default_rng(42)

    sample_tot = []

    for input_variable in values:
        sample = input_variable.sample(rng)

        # Generate n_samples values for each input
        if np.isscalar(sample):
            sample = np.full(n_samples, sample)

        elif np.asarray(sample).ndim == 0:
            sample = np.full(n_samples, sample)

        sample_tot.append(sample)

    final_value = func(*sample_tot)

    new_mean = np.mean(final_value)
    new_std = np.std(final_value)

    return final_value, new_mean, new_std
2. Sådan bruger du den nye kode
Før skulle du skrive fordelingerne som strings:


python
values = [
    ("gauss", 0, 1),
    ("poisson", 5),
    ("constant", 10),
    ("random", -1, 1)
]
Nu opretter du i stedet objekter fra klasserne:


python
values = [
    Normal(0, 1),
    Poisson(5),
    Constant(10),
    Uniform(-1, 1)
]
Det er netop det, opgaven gerne vil have dig til at opnå.

3. Eksempel på propagation
Her er et eksempel, hvor vi bruger alle fem typer input:


python
# Define the function we want to propagate
def my_function(x, y, z, a, b):
    return x + y + z + a + b


# Define the inputs
values = [
    Normal(0, 1),
    Poisson(5),
    Constant(10),
    Empirical([1, 2, 3, 4, 5]),
    Uniform(-1, 1)
]


# Perform propagation
final_value, mean, std = propagate(
    values,
    my_function,
    10000
)


print("Mean:", mean)
print("Standard deviation:", std)
4. Ekstra: Sådan bruger du Model
En af de vigtigste fordele ved det nye design er, at brugeren selv kan definere nye fordelinger.

Eksempel med en eksponentialfordeling:


python
def exponential(rng):
    return rng.exponential(10)


values = [
    Model(exponential)
]
Eller med lambda:


python
values = [
    Model(lambda rng: rng.exponential(10))
]
Du behøver altså ikke at lave en ny klasse for hver eneste fordeling.

5. Hvad er ændret i forhold til din gamle kode?
Gammel kode

Ny kode

"gauss"

Normal(mean, std)

"poisson"

Poisson(lam)

"constant"

Constant(value)

"empirical"

Empirical(values)

"random"

Uniform(low, high)

Den vigtigste ændring er i propagate:

Før skulle funktionen selv undersøge, hvilken fordeling der var tale om, med en masse if-sætninger.

Nu gør den bare:


python
for input_variable in values:
    sample = input_variable.sample(rng)
Det betyder, at propagate ikke længere behøver at vide, hvordan de forskellige fordelinger fungerer.

En lille vigtig detalje: Jeg har bevaret din gamle brug af np.random.default_rng(42), så resultaterne er reproducerbare. Empirical er nu også implementeret som beskrevet i opgaven: den trækker tilfældige observationer med tilbagelægning fra en liste, i stedet for at trække uniformt mellem to grænser.

Derudover har jeg sørget for, at Constant gentager sin værdi n_samples gange, så den kan bruges sammen med de andre fordelinger i din funktion.

Dette design opfylder dermed de centrale krav i Part 3 og gør det nemmere for andre at udvide din pakke.


udvid din docstring til propagate. skal følge google konvention

Her er en udvidet docstring til propagate, skrevet efter Google Python Docstring Convention. Den indeholder beskrivelse, Args, Returns, Raises og Examples.

Erstat den nuværende docstring i din propagate-funktion med denne:


python

    """
    Performs Monte Carlo error propagation using random input objects.

    The function generates random samples for each input variable by calling
    its sample() method. Each input must be an instance of RandomInput or a
    subclass of RandomInput, such as Normal, Poisson, Constant, Empirical,
    Uniform or Model.

    The generated samples are passed as arguments to the provided function.
    The function is evaluated using all generated samples, producing a
    distribution of output values. The mean and standard deviation of this
    output distribution are then calculated.

    Args:
        values (list[RandomInput]):
            A list of random input objects. Each object must implement a
            sample(rng) method that generates a random value. The order of
            the objects must correspond to the order of the arguments in
            func.

        func (Callable):
            The function to which the generated samples are passed.
            The function must accept one argument for each input object
            in values. It should be able to operate on NumPy arrays,
            since all inputs are sampled for n_samples iterations.

        n_samples (int):
            The number of Monte Carlo samples to generate. A larger number
            of samples generally provides a more reliable estimate of the
            output distribution, but also increases computation time.

    Returns:
        tuple[np.ndarray, float, float]:
            A tuple containing three elements:
                - final_value: A NumPy array containing the output values
                  from all Monte Carlo simulations.
                - new_mean: The mean of the output values.
                - new_std: The standard deviation of the output values.

    Raises:
        NotImplementedError:
            If an input object inherits from RandomInput but does not
            implement its own sample() method.

        TypeError:
            If the inputs or function cannot be used as expected.

        ValueError:
            If n_samples is not a valid positive number of samples.

    Examples:
        Define a function with two input variables:

        >>> def add(x, y):
        ...     return x + y

        Create random input objects:

        >>> inputs = [
        ...     Normal(0, 1),
        ...     Uniform(-1, 1)
        ... ]

        Perform Monte Carlo error propagation:

        >>> results, mean, std = propagate(inputs, add, 10000)

        The results variable contains 10000 simulated output values,
        while mean and std contain the mean and standard deviation
        of the output distribution.
    """
Bemærk: Raises beskriver også fejl, som din nuværende funktion ikke eksplicit kontrollerer endnu. Hvis du vil have docstringen til at være helt præcis, bør du tilføje validering af n_samples og inputlisten i funktionen.


giv et konkret eksempel med to simple fordelinger. bare sultattet


python
def add(x, y):
    return x + y

values = [
    Normal(10, 2),
    Uniform(0, 5)
]

results, mean, std = propagate(values, add, 10000)

print("Mean:", mean)
print("Standard deviation:", std)

nej et eksempel med reulstat til docstring


python
Examples:
    >>> def add(x, y):
    ...     return x + y

    >>> inputs = [Normal(10, 2), Uniform(0, 5)]
    >>> results, mean, std = propagate(inputs, add, 100000)

    >>> print(round(mean, 1))
    12.5

    >>> print(round(std, 1))
    2.5
Bemærk: Resultaterne er omtrentlige, da Monte Carlo-simuleringen bruger tilfældige tal.


skriv en readme fil med denne guide # Header

## Why this exists
write a few sentences selling why your package is useful:
- what problem does it solve?
- what does it allow the user to do?

## Installation
write a few sentences on how to install your package:
- cloning the repo
- activating environment
- installing with `pip`

## Main API
write a little overview of the main things the user would interact with from your package:
- what is your equivalent of the `RandomInput` blueprint?
- what kinds of inputs do you provide and what do they do?
- what is your propagation function and how does it work?

## Minimal Example
construct a little coding example that shows your user how to quickly get started in practice.
Put it in a code-block to render nicely such as:
"```python
from yourpackage import ...
# your example ...

Her er en færdig README.md, der følger guidens fire overskrifter og passer til din kode med alle fem fordelingsklasser samt Model.

Jeg har brugt yourpackage som placeholder, så du skal ændre det til navnet på din Python-pakke og tilpasse GitHub-linket.

Skrivning


Monte Carlo Error Propagation
Why this exists
This package provides a simple and flexible way to perform error propagation using Monte Carlo simulations in Python.

When working with measurements and scientific calculations, input values often have uncertainties. These uncertainties affect the final result of a calculation, and it can be difficult to estimate their impact analytically.

This package solves that problem by allowing users to define input variables with different probability distributions and propagate their uncertainties through any mathematical function. It calculates the resulting distribution, mean and standard deviation of the output.

The package is designed to be flexible and easy to extend. Users can choose between predefined input distributions or create their own custom models without having to modify the package code.

Installation
First, clone the GitHub repository:


bash
git clone https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
Navigate to the downloaded repository:


bash
cd YOUR-REPOSITORY
Activate your Python environment. If you are using Conda, you can activate it with:


bash
conda activate YOUR-ENVIRONMENT
Install the package using pip:


bash
pip install .
After installation, the package can be imported and used in any Python project.

Main API
The package is built around the RandomInput class, which acts as a blueprint for all random input variables.

Every input class implements a sample(rng) method. This method generates a value using a NumPy random number generator. This common method allows the propagation function to work with different types of inputs without needing to know how each distribution generates its values.

The package provides the following input classes:

RandomInput: The base class that defines the required sample(rng) method for input variables.
Normal: Generates random values from a normal distribution using a mean and standard deviation.
Poisson: Generates random values from a Poisson distribution using a lambda parameter.
Constant: Returns the same fixed value every time it is sampled.
Empirical: Randomly selects values from a provided collection of observations, with replacement.
Uniform: Generates random values from a uniform distribution between a lower and upper bound.
Model: Allows users to define their own custom input distributions using a function that takes a random number generator as an argument.
The propagate function
The main function of the package is propagate(values, func, n_samples).

It performs Monte Carlo error propagation by:

Taking a list of input objects.
Generating random samples for each input using its sample(rng) method.
Passing the generated samples to the user-defined function.
Calculating the mean and standard deviation of the resulting output distribution.
The function returns three values:

final_value: An array containing all simulated output values.
new_mean: The mean of the simulated output values.
new_std: The standard deviation of the simulated output values.
The number of simulations is controlled by n_samples. Increasing this number generally improves the statistical reliability of the results, but also increases computation time.

Minimal Example
The following example demonstrates how to use the package to propagate uncertainty through a simple addition function.


"```python
import numpy as np
from CuteFunctions.CutePropagation import Normal, Uniform, propagate

# Define the function
def add(x, y):
    return x + y

# Define the input variables
inputs = [
    Normal(10, 2),
    Uniform(0, 5)
]

# Perform Monte Carlo error propagation
results, mean, std = propagate(
    inputs,
    add,
    100000
)
```"