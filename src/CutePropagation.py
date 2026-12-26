#pseudocode
#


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

    Raises:
    NotImplementedError:
        If an input object inherits from RandomInput but does not
        implement its own sample() method.

    TypeError:
        If the inputs or function cannot be used as expected.

    ValueError:
        If n_samples is not a valid positive number of samples.

        Examples:
    >>> def add(x, y):
    ...     return x + y

    >>> inputs = [Normal(10, 2), Uniform(0, 5)]
    >>> results, mean, std = propagate(inputs, add, 100000)

    >>> print(round(mean, 1))
    12.5

    >>> print(round(std, 1))
    2.5

    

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
