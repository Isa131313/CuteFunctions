# Instructions for DatF Mandatory Project Part 3
This is a guide for the design changes we want you to implement for Part 3 in order to make your package more versatile and sharable. Looking back at Part 2, while the implementation allowed us to solve a lot of problems without repeatedly writing the same error propagation code, it has two main weaknesses:

1. **Rigidity**: if you want to be able to handle a new distribution, you need to go and edit the package code. You should have experienced this when needing a `uniform` input distribution for the last exercise.
2. **Locality**: your package currently exists in a particular folder on your computer and is only known to .py files and .ipynb notebooks placed in the same folder. If you want to use it for your next lab report, you thus have to either copy it or manually tell your lab notebook where it lives every time. Both solutions are fragile and bad practice.

Here in Part 3 we will resolve both of these issues; **Rigidity** by using classes and **Locality** by making your package *installable* into any conda environment of your choice - just like NumPy or Matplotlib. Lastly, you will publish your package on GitHub, document it, then download and install **a friend's package** and use **that** to solve the Tasks in the `project-exercises.ipynb` notebook. 

**Please follow this guide in order an read everything before proceeding to exercises** 

## 0. Making your `MandatoryProject` folder ready for Part 3
By now, your project folder probably looks something like:
```bash
MandatoryProject/
    .git/ #hidden folder
    .gitignore
    yourpackage/
        __init__.py 
        propagation.py
    project-exercises.ipynb
    instructions-part2.md
    media/
    data/
```
As in Part 2, we will delete the files we no longer need and bring the new ones in for Part 3. **NOTE:** some of you felt un-easy about this, but because you are using Git to version control, none of your work will actually be lost. You can always get back to it using the `git checkout <commit_id>` command, and go back again to your most recent work using `git switch main`. (Try for instance to jump back to when you handed in Part 1 now) 

### Deleting files
Go ahead and delete `project-exercises.ipynb`, `instructions-part2.md`, `media/`, and `data/`. Then add and commit the change. (See that you can get them back with `git checkout <commit_id>`). Keep your package folder and the `.gitignore`.

### Bring in new files
From the course website, paste in `instructions-part3.md`, the new `media/` folder, and the `project-exercises.ipynb` notebook. Then add and commit the changes.

### Edit .gitignore
Finally, update your `.gitignore` file to contain:
```bash
**/__pycache__/ # don't track machine-specific python compilation files
**/*.egg-info/ # don't tack machine-specific package installation files
.vscode/ # don't track project-specific VS Code settings
```
The `*.egg-info/` files has to do with installation into environments. As with `__pycache__`, it is machine sepecific and good practice to exclude from version control. As always and moving forward: add and commit the changes.
## 1. Making your package installable
In order to make your package installable into a conda environment, we will do two things:
1. Change your folder structure slightly to a standardized `src/` layout
2. Create a `pyproject.toml` file with installation instructions

### Changing layout
By default, installation tools look for installable package code under a folder named `src/`. Simply create such a folder and move your package into it, so you get something like:
```bash
MandatoryProject/
    src/
        yourpackage/
            __init__.py
            propagation.py
    ... 
```

### Installation instructions
Create a new file named `pyproject.toml`. This file offers near endless opportunities for managing big python projects in the future, but a minimal schema can look like this:
```TOML
[build-system]
requires = ["setuptools>=77"]
build-backend = "setuptools.build_meta"

[project]
name = "yourpackage" # edit
version = "0.1.0" # standard for first iteration of projects under development
description = "Mandatory project for DatF - building a Monte Carlo Uncertainty Propagation Package" # edit
requires-python = ">=3.10" # indicate to conda/pip what version of python your package is compatible with

authors = [
    { name = "Andreas Stillits", email = "andreas.stillits@nbi.ku.dk" }, # edit
]
```
Copy this content into your file, and update `name` to the same name as the folder now under `src/`, the `description`if you like, and the `authors` information. 

### Installing a package into a conda environment
You are now ready to install your package! To do it, proceed as follows:

In the terminal:
   1. Navigate to the directory containing `src/` and `pyproject.toml` (i.e. `MandatoryProject/` here)
   2. Activate the conda environment you want to install into
   3. Install the package using `pip install -e .`

The `.` means "install the package you find _here_", and the `-e` flag makes it an *editable* installation. This means that if you make changes in your package, they will automatically be reflected in the environment installation - otherwise you would have to re-install/update after making changes.

### Verify your installation
In the active environment, run `conda list <your package name>`. You should see your package's name and the version number from the `pyproject.toml` file. Additionally, make a python file some arbitrary place outside `MandatoryProject/` and verify that you can indeed now import and use your package there.

## 2. Publishing your package on GitHub
Amazing, you are now ready to get your package out in the world for others to use! First thing we need is a profile on GitHub (skip this step if you have one already)

### Make a profile on GitHub
Go to [GitHub](https://www.github.com/) and click the `Sign Up` button. Provide an email, username, and pick a password. On GitHub you can host code as *repositories*. These can be `Private` but will for our purposes be `Public` so others can view and download your code. 

### Make a repository for your package
1. Go to your `Repositories` menu - usually a little icon of a book in the top right corner.
2. Click `New Repository`
3. Give it a name, for instance your package's name
4. Choose visibility `Public`
5. **Leave all other settings untouched**
6. Click `Create repository`

You now have a fresh empty repository that we can link your local `MandatoryProject/` folder to using Git!

### Connecting your project folder to your new GitHub repository
1. On your repository page, find the HTTPS link that identifies your repository. It should have the form:
`https://github.com/<username>/<repository>.git
`
2. In your terminal, go to your project folder and run:  
`git remote add origin <HTTPS link>`
3. Then "push" your local code to the GitHub repo via:  
`git push -u origin main`

This command may require you to log in to GitHub. Refreshing your GitHub repository page, you should now see all your local files published!

*(The above final command assumes that your Git branch is named `main`. If that is not the case, you can rename it using `git branch -M main`)*

### Git workflow with a remote
Now that you have a remote repository connected to you local project folder, your daily Git workflow gets the added layer of pushing your local changes once in a while. You dont have to push after every commit - only when you want changes to be visible on GitHub. For example:
```bash
# starting on Part 3

# >>> deleting files from Part 2
git add . # stage changes to all files in the folder at once
git commit -m "Deleted files not needed for Part 3" # commiting the deletion

# >>> pasting files for Part 3
git add .
git commit -m "Added downloaded files for Part 3"

git push # Both commits now materialize on GitHub
```
*NOTE: the `-u origin main` part from before is only needed the first time you connect to a remote. After that you just write `git push`.*

### Documenting your package on GitHub
Apart from comments, type hints, and docstrings in your code, it is good practice when sharing a tool to write an easily understandable description of what you code contains, how it works, and how to use it. By convention, this is done in a Markdown file named `README.md`. In there you can use all the formatting tricks I also use in this file, and GitHub will automatically recognize it an make it a nicely rendered front page of your repository. Markdown files are also great to know in the context of AI tools, so it pays off to look a little into it here :)

You are not required to document the state of your code from Part 2, but for now create an empty `README.md` file in your project folder and put in a descriptive header of your choice, fx:  
```Markdown
# A Python Package for Ease-of-use Uncertainty Propagation
```
Commit and push it to GitHub to see it render. You will return to this file once you have re-designed you package, but leave it here for now.
## 3. Re-design using Classes
We have now resolved the **Locality** issue. Your package can be downloaded from GitHub by anyone, and once installed into an environment it can also be imported and used in any python project. Next up is **Rigidity**: we want to make it easy for others to use and extend without having to edit the package's code.

### The core problem
In the Part 2 implementation, we describe inputs with an identifier like "normal" or "empirical", and the values needed to define the distributions. For instance:  
```python

inputs = [
    #(identifier, *values) pairs
    ("normal", 0.0, 1.0), # first input is normal distributed with mean 0.0 and std deviation 1.0
    ("uniform", -1.0, 1.0) # second input is uniformly distributed in the interval [-1,1]
]
```
When our propagation function draws random numbers, it needs to recognize the identifier and execute the correct piece of code, for instance:
```python
def propagate(...):
    ...
    for identifier, *values in inputs:
        if identifier == "normal":
            sample = rng.normal(values[0], values[1]) # draws a number from N(0.0, 1.0)
        ...
        elif identifier == "uniform":
            sample = rng.uniform(values[0], values[1]) # draws a number from U(-1.0, 1.0)
        ...
```

What makes this design rigid, is that `propagate` has to do different things for different inputs, which leads to the long `if/elif/else`chain. As a consequence, when we needed a `uniform` input in the last `Task` of Part 2, we had to go and add a new `elif` statement - telling `propagate` how to produce uniformly distributed random numbers. In this design, whenever we need a new kind of input, we have to edit the package code. The problem is really that **the propagation function has too much responsibility for _how_ random numbers are generated.** 

### The Solution
A more versatile design option, is to upgrade the inputs to objects that can **provide** random numbers, rather than being a recipe for how to generate them. We can do this using *Classes*. Lets consider the Normal distribution as an example. In the Part 2 implementation, this would be encoded in an input like: `("normal", mean, std)` which the propagation function recognizes an uses to call NumPy's `rng.normal(mean, std)`. We can instead make this a class like this:
```python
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
```
We could similarly define a `Uniform` class that takes in `low` and `high` bounds and then calls `rng.uniform(low, high)`, or a `Poisson` or `Exponential` and so on. This is fine and all, but it looks like doing the same thing just got a lot more complicated - **what have we really won?** Well, lets look at how the same code as before would look; we define inputs and propagate:
```python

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

```
Here is the trick: by wrapping the NumPy calls in the same `.sample(rng)` method, **we have achieved that all inputs can behave the same** for all `propagate` cares. The function doesn't have to know anything about how random numbers are generated, it just calls `.sample(rng)` and the inputs provide random numbers themselves. Consequently, a user could now invent any kind of input and as long as it has a `.sample(rng)` method, it will work with your propagation function!

> TASK: Try making classes for `Uniform` and `Poisson` inputs.

### Three kinds of random inputs
While it is handy to provide a user with these special distributions, we can make the package much more powerful by considering what kinds of random inputs we can really have in a more abstract sense. In the above design, a valid input is basically anything that has the `sample` method, can be given a random number generator (rng), and return a value. We can write this convention down in python as a custom class/type like this:
```python
from typing import Any # import a type hint that allows any kind of variable type

class RandomInput:
    """Basic class for representing random variables""" 
    def sample(self, rng: np.random.Generator) -> Any:
        ... # leave unspecified - this is going to be different across different kinds of inputs
```
Notice how we didn't write an `__init__` function. Think of this as a blue print - we are just defining what it takes to be a valid input in the eyes of our package: "to have the `.sample(rng)` method."

Now, what kinds of inputs can we have? **In Part 3 you are required to implement at least these three:**
- `Constant`: variables that always return the same value - for instance $g$ in the Canon Ball exercise.
- `Empirical`: drawing values from a provided set of observations (with replacement)
- `Model`: anything that can be represented as a function - either a standard distribution (normal, uniform, etc.) or something custom.

`Constant` should be initialized with a value and return that value when we call `sample`. `Empirical` should be initialized with a set/list/tuple of values and pick one randomly whenever we call `sample`. Lastly, `Model` should be initialized with a function definition and call it whenever we call `sample`, here is an example implementation:
```python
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
```
What we have won by storing `model` as an attribute and wrapping it in `sample` like this, is again that our propagation function doesn´t have to know how `model` generates numbers - it just has to call `sample` like with any other kind of input. Using `Model` now, a user could for instance implement an exponential distribution with decay rate $10$ like this:
```python
# using standard function definition
def exponential(rng: np.random.Generator) -> float:
    return rng.exponential(10)

inputs = [
    Model(exponential)
]

# or in a single line using python's `lambda`:
inputs = [Model(lambda rng: rng.exponential(10))] 
# `lambda` lets you define simple functions in a single line where `:` separates the argument and what is returned.
```
But it could be ANY kind of function - it just has to take an rng and return a random value. This is handy because **it avoids that the user has define a whole class like we just did.** Now we provided a `Model` class as part of the package that can take in any function, so the user can just think in terms of simple functions instead.

### Summary of what you need to do
To recap, here are the things you need to do to adopt the new package design. Feel free to choose your own names of variables and classes to make it your own - but as always document what they do with good comments and/or docstrings.

1. Write the blue print class `RandomInput`
2. Implement the three basic kinds of inputs: `Constant`, `Empirical`, `Model`
3. Update your propagation function to take in `inputs` of type `list[RandomInput]` and change the core loop so it calls the `sample` method for each input variable.
4. To increase convenience for your users, write special classes for the standard distributions you find shows up very often (`Normal`, `Uniform`, etc.)
5. Optional: edit your package's `__init__.py` file so users can import your classes and functions directly from the package name (see last part of `instruction-part2.md`)


### Suggested package layout
In order to make it easier for others to get into your package, it can be nice to split your code across multiple .py files with informative names. A layout could look something like this:
```bash
MandatoryProject/
    src/
        yourpackage/
            __init__.py    # define what users can import directly from the package name - see end of instruction-part2.md
            kinds.py       # define `RandomInput` and the basic kinds `Constant`, `Empirical`, `Model`
            standards.py   # define helpful standard distributions like `Normal`, `Uniform`, etc.
            propagation.py # define the core `propagate` function
    ...
```
When you then need fx the `RandomInput` class for type hinting in `propagation`, you just import it from `kinds.py` like: `from yourpackage.kinds import RandomInput`. Everything could of course also be in one big file - that is a matter of taste. 

### Go try implementing it!
You should now have all the pieces you need to modify your Part 2 solution into the new class-oriented design. Don't worry if it feels overwhelming at first. A good start could be to solve the point-exercises on classes to familiarize yourself with them. You can always reach out to your TAs, they are available and ready to help :)
You can use Tasks from previous project exercises to test your implementation as you develop it - **but save `project-exercises.ipynb` for solving with a friend's package _(guide in the start of the notebook)_.**


## 4. Documentating your package
Now that you have implemented your Part 3 package solution, it is time to make it ready for someone else to download and use. That means: writing a good README.md file where you explain what you have built and how to use it. Here is a template we want you to follow:

```Markdown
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
```
**You will link your GitHub repository at the start of `project-exercises.ipynb` and your TA will verify that you documented your package well.** The point here is not perfection, but to think about how you can make it as easy as possible for a scientific collaborator to understand what you did and how to use it.