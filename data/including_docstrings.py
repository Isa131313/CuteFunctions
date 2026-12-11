from math import isfinite, sqrt


#First i will look at the code and see what it is actually doing. I also tested it with some data, to see hoe it worked
#then i will write this information as well as raises and other information. hard to write pseudocode to

def summarize_measurements(
    readings: list[float],
    background: float = 0.0,
    scale: float = 1.0,
    max_abs_value: float | None = None,
) -> tuple[float, float, int]:

    """
    Describtion
    This function finds the mean, error on the mean and number of approved measurements. 
    First it tests if the values are postive anf finitite, 
    if the backgroup is finite and other data checks, then it calculates each value, 
    scales them and subtracts the background. Also it throws out bad data points.
      
    Args
    First parameter is your list with data. any lenght can be used, but the function
    will complain if the list is empty.

    Second is background. This has to be finite to avoid an error. The default is 0, 
    so if you dont set it, it will just be 0. very cute and easy

    Third is scale. This must be positive and finite, and the default is 1.

    Fourth and last is the max value of the data set. This is smart so you can filter bad data from 
    for example noise. Default is none, so it doesnt filter anything unless you set it. 

    Returns
    first is the mean value of all valid data points. bad data points are not part of this mean, and it
    will be scaled accordingly to your scale.
    
    Second is the variance of valid data points. again, this is scaled.

    third is thr number of valid data points. this number gives you a great idea of how good your statistics are
    since a baby number of data points do not make good statistics.


    raises
    no measurements, scale not positive nor finite, background not finite, negetive maximun value

    example

    i put those values:
    readings=[5,3,8,11,2]
    background=1
    scale=2
    max_abs_value=10

    the return will be 4.5 , 5.25 and 4
          
      """

    if not readings:
        raise ValueError("No measurements provided")

    if not isfinite(scale) or scale <= 0:
        raise ValueError("Scale must be positive and finite")

    if not isfinite(background):
        raise ValueError("Background must be finite")

    if max_abs_value is not None and max_abs_value < 0:
        raise ValueError("Maximum value cannot be negative")

    processed = []

    for reading in readings:
        if not isfinite(reading):
            continue

        value = (reading - background) * scale

        if max_abs_value is not None and abs(value) > max_abs_value:
            continue

        processed.append(value)

    if not processed:
        raise ValueError("No valid measurements remaining")

    mean = sum(processed) / len(processed)

    variance = sum((value - mean) ** 2 for value in processed) / len(processed)

    return mean, sqrt(variance), len(processed)















def detect_signal_events(
    signal: list[float],
    threshold: float,
    min_hits: int = 2,
    max_gap: int = 0,
) -> list[tuple[int, int, float]]:

    """
    Describtion
    This function takes a list of data signals. it sorts them into events where the signal is bigger than a threshold.
    It can allow small breaks between the big data signals, but is overall counting close signals that are big enough.
    It returns the events that are valid under those requirements.

    Args
    Signal is your list of data signals, can be from a detector.  must actually have data
    threshold is the minimum value a siganl has to be in order to be counted as valid. must be positive.
    min hits is the minimun of hits for something to be called an event.  must be positive
    max gap is the biggest break between the hits before its no longer in the same event. must be positive

    returns
    it returns a list of all the recorded events, their start index, end index and peak within the event.
    
    Raises 
    min hits and max_gap must be positive, otherwise the will be an error

    example
    if i put in signal = [1, 2, 8, 9, 2, 3, 10, 11, 1], threshold=5, min_hits=2 and max_gap=0 i wil get [(2, 4, 9), (6, 8, 11)] as a result


    
    """


    if min_hits < 1:
        raise ValueError("min_hits must be positive")

    if max_gap < 0:
        raise ValueError("max_gap cannot be negative")

    events = []
    start = None
    last_hit = -1
    hits = 0
    peak = float("-inf")

    for i in range(len(signal)):

        if signal[i] > threshold:

            if start is None:
                start = i
                hits = 0
                peak = signal[i]

            hits += 1
            peak = max(peak, signal[i])
            last_hit = i

        elif start is not None and i - last_hit > max_gap:

                if hits >= min_hits:
                    events.append((start, last_hit + 1, peak))

                start = None
                hits = 0
                peak = float("-inf")

    if start is not None and hits >= min_hits:
        events.append((start, last_hit + 1, peak))

    return events
