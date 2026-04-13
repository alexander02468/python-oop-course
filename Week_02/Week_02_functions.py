# -*- coding: utf-8 -*-
"""
Helper functions for Lesson 3, problem set
@author: bakeral
"""

import numpy as np
import scipy.integrate

def read_data_from_csv(filepath):
    """
    Reads a file from a csv. There should be no header and the values are cast
    into two numpy arrays
    
    Parameters
    ----------
    filepath : string
        String for filepath to read in
        
    Returns
    -------
    Tuple of two numpy arrays corresponding to the first and second column.

    """
    
    x, y = np.genfromtxt(filepath, dtype=np.float, unpack=True, delimiter=',')
    
    return x, y
    
def trap_int(x, y):
    """    
    Use trapezoidal integration to integrate y*dx
    
    Parameters
    ----------
    x : np.array
        x values for integration
    y : np.array
        y values for integration
    
    Returns
    -------
    numpy array of y values
    """
    
    return scipy.integrate.cumtrapz(y, x)
    
def central_difference(x, y):
    """
    Differentiates using a gradient function. This uses the central difference
    method to calculate the derivative at each x value. Edge cases use a linear
    approximation.
    
        Parameters
    ----------
    x : np.array
        x values for derivative
    y : np.array
        y values for derivate
    
    Returns
    -------
    numpy array of dy/dx for each x value
    
    """
    
    diff_y = np.gradient(y, x)
    
    return diff_y